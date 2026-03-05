import feedparser
import requests
import certifi
from bs4 import BeautifulSoup
from datetime import datetime, timezone, timedelta
import time
import logging
from config import (
    TWITTER_ACCOUNTS, NITTER_INSTANCES, TWITTER_FALLBACK_RSS, COMPANY_WEBSITES,
    RSS_FEEDS, COMPANY_NEWS_RSS, MAX_ITEMS_PER_SOURCE, MAX_AGE_HOURS
)

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger(__name__)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

SESSION = requests.Session()
SESSION.headers.update(HEADERS)
SESSION.verify = certifi.where()


def _fetch_feed(url: str) -> feedparser.FeedParserDict:
    """Fetch RSS via requests (handles SSL correctly on macOS) then parse."""
    resp = SESSION.get(url, timeout=15)
    resp.raise_for_status()
    return feedparser.parse(resp.content)

CUTOFF = datetime.now(timezone.utc) - timedelta(hours=MAX_AGE_HOURS)


def _entry_date(entry) -> datetime:
    """Parse a feedparser entry's date into an aware datetime, or now if missing."""
    for field in ("published_parsed", "updated_parsed"):
        t = getattr(entry, field, None)
        if t:
            return datetime(*t[:6], tzinfo=timezone.utc)
    return datetime.now(timezone.utc)


def _is_recent(entry) -> bool:
    return _entry_date(entry) >= CUTOFF


def _clean(text: str) -> str:
    if not text:
        return ""
    return BeautifulSoup(text, "html.parser").get_text(separator=" ").strip()


# ---------------------------------------------------------------------------
# RSS feeds (news outlets + company feeds)
# ---------------------------------------------------------------------------

def scrape_rss_feeds(feeds: list[dict]) -> list[dict]:
    items = []
    for feed in feeds:
        try:
            parsed = _fetch_feed(feed["url"])
            count = 0
            for entry in parsed.entries:
                if not _is_recent(entry):
                    continue
                items.append({
                    "source": feed["name"],
                    "title": _clean(entry.get("title", "")),
                    "url": entry.get("link", ""),
                    "summary": _clean(entry.get("summary", ""))[:300],
                    "date": _entry_date(entry),
                    "type": "news",
                })
                count += 1
                if count >= MAX_ITEMS_PER_SOURCE:
                    break
            log.info(f"RSS {feed['name']}: {count} items")
        except Exception as e:
            log.warning(f"RSS error {feed['name']}: {e}")
    return items


# ---------------------------------------------------------------------------
# Twitter / X via Nitter RSS
# ---------------------------------------------------------------------------

def _nitter_rss_url(instance: str, handle: str) -> str:
    return f"{instance}/{handle}/rss"


def scrape_twitter_accounts() -> list[dict]:
    items = []
    for account in TWITTER_ACCOUNTS:
        fetched = False
        for instance in NITTER_INSTANCES:
            url = _nitter_rss_url(instance, account["handle"])
            try:
                parsed = _fetch_feed(url)
                if not parsed.entries:
                    continue
                count = 0
                for entry in parsed.entries:
                    if not _is_recent(entry):
                        continue
                    items.append({
                        "source": f"@{account['handle']} ({account['name']})",
                        "title": _clean(entry.get("title", ""))[:140],
                        "url": entry.get("link", "").replace(
                            instance, "https://twitter.com"
                        ),
                        "summary": _clean(entry.get("summary", ""))[:300],
                        "date": _entry_date(entry),
                        "type": "twitter",
                    })
                    count += 1
                    if count >= MAX_ITEMS_PER_SOURCE:
                        break
                log.info(f"Twitter @{account['handle']} via {instance}: {count} items")
                fetched = True
                break
            except Exception as e:
                log.warning(f"Nitter {instance} @{account['handle']}: {e}")
        if not fetched:
            log.warning(f"Could not fetch @{account['handle']} from Nitter — using fallback RSS")
    return items


def scrape_twitter_fallback() -> list[dict]:
    """When Nitter is unavailable, pull from RSS fallback sources for each account."""
    items = scrape_rss_feeds(TWITTER_FALLBACK_RSS)
    for item in items:
        item["type"] = "twitter"
    return items


# ---------------------------------------------------------------------------
# Company website scraping (press / blog pages)
# ---------------------------------------------------------------------------

def _scrape_company_page(company: dict) -> list[dict]:
    items = []
    try:
        resp = SESSION.get(company["url"], timeout=10)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        # Try to find news/article links on the page
        candidates = soup.select(company["selector"])
        if not candidates:
            # Fallback: find all <a> tags with meaningful text near date hints
            candidates = soup.find_all("article") or soup.find_all("div", class_=lambda c: c and "post" in c.lower())

        for el in candidates[:MAX_ITEMS_PER_SOURCE]:
            link = el.find("a")
            heading = el.find(["h1", "h2", "h3", "h4"])
            if not link and not heading:
                continue
            title = _clean((heading or link).get_text()) if (heading or link) else ""
            href = link["href"] if link and link.get("href") else company["url"]
            if href.startswith("/"):
                from urllib.parse import urlparse
                base = urlparse(company["url"])
                href = f"{base.scheme}://{base.netloc}{href}"
            para = el.find("p")
            summary = _clean(para.get_text())[:300] if para else ""
            if title:
                items.append({
                    "source": company["name"],
                    "title": title,
                    "url": href,
                    "summary": summary,
                    "date": datetime.now(timezone.utc),  # page scraping has no reliable date
                    "type": "company",
                })
        log.info(f"Website {company['name']}: {len(items)} items")
    except Exception as e:
        log.warning(f"Website error {company['name']}: {e}")
    return items


def scrape_company_websites() -> list[dict]:
    items = []
    for company in COMPANY_WEBSITES:
        items.extend(_scrape_company_page(company))
        time.sleep(1)  # polite crawling
    return items


# ---------------------------------------------------------------------------
# Main entry point
# ---------------------------------------------------------------------------

def collect_all() -> dict:
    log.info("=== Collecting all drone news sources ===")
    twitter = scrape_twitter_accounts()
    if not twitter:
        log.info("Nitter unavailable — using fallback RSS for Twitter section")
        twitter = scrape_twitter_fallback()
    return {
        "twitter":      twitter,
        "news":         scrape_rss_feeds(RSS_FEEDS),
        "company_news": scrape_rss_feeds(COMPANY_NEWS_RSS),
        "company_sites": scrape_company_websites(),
    }


if __name__ == "__main__":
    data = collect_all()
    for category, items in data.items():
        print(f"\n--- {category.upper()} ({len(items)} items) ---")
        for item in items[:3]:
            print(f"  [{item['source']}] {item['title']}")
            print(f"    {item['url']}")
