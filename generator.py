from datetime import datetime, timezone
from jinja2 import Environment, FileSystemLoader
import os

TEMPLATE_DIR = os.path.join(os.path.dirname(__file__), "templates")


def generate_newsletter(data: dict) -> str:
    """Render the newsletter HTML from collected data."""
    env = Environment(loader=FileSystemLoader(TEMPLATE_DIR))
    template = env.get_template("newsletter.html")

    twitter_items      = sorted(data.get("twitter", []),       key=lambda x: x["date"], reverse=True)
    news_items         = sorted(data.get("news", []),           key=lambda x: x["date"], reverse=True)
    company_news_items = sorted(data.get("company_news", []),   key=lambda x: x["date"], reverse=True)
    company_site_items = data.get("company_sites", [])

    return template.render(
        date=datetime.now(timezone.utc).strftime("%B %d, %Y"),
        twitter_items=twitter_items,
        news_items=news_items,
        company_news_items=company_news_items,
        company_site_items=company_site_items,
        total=sum(len(v) for v in data.values()),
    )


def save_newsletter(html: str, output_dir: str = "output") -> str:
    os.makedirs(output_dir, exist_ok=True)
    filename = f"newsletter_{datetime.now().strftime('%Y%m%d')}.html"
    path = os.path.join(output_dir, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    return path
