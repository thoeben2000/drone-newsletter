# Sources configuration for the autonomous drone newsletter

# Top 10 Twitter/X accounts (scraped via Nitter RSS)
TWITTER_ACCOUNTS = [
    {"handle": "Skydio",           "name": "Skydio"},
    {"handle": "zipline",          "name": "Zipline"},
    {"handle": "Wing",             "name": "Wing (Alphabet)"},
    {"handle": "AeroVironment",    "name": "AeroVironment"},
    {"handle": "AndurilIndustries","name": "Anduril Industries"},
    {"handle": "DJIGlobal",        "name": "DJI Global"},
    {"handle": "DroneLife",        "name": "DroneLife"},
    {"handle": "DroneDJ",          "name": "DroneDJ"},
    {"handle": "CommercialUAV",    "name": "Commercial UAV News"},
    {"handle": "ShieldAI",         "name": "Shield AI"},
]

# Nitter instances to try (public mirrors of Twitter as RSS)
# Note: most public Nitter instances are now dead. The scraper falls back to
# Google News RSS for each company when Nitter is unavailable.
NITTER_INSTANCES = [
    "https://nitter.poast.org",
    "https://nitter.privacydev.net",
    "https://nitter.1d4.us",
]

# Google News RSS searches for each Twitter account (fallback when Nitter is down)
TWITTER_FALLBACK_RSS = [
    {"handle": "Skydio",           "name": "Skydio",           "url": "https://news.google.com/rss/search?q=Skydio+site:twitter.com+OR+site:x.com&hl=en-US&gl=US&ceid=US:en"},
    {"handle": "zipline",          "name": "Zipline",           "url": "https://news.google.com/rss/search?q=Zipline+drone+twitter&hl=en-US&gl=US&ceid=US:en"},
    {"handle": "Wing",             "name": "Wing (Alphabet)",   "url": "https://news.google.com/rss/search?q=Wing+Alphabet+drone+delivery+twitter&hl=en-US&gl=US&ceid=US:en"},
    {"handle": "AeroVironment",    "name": "AeroVironment",     "url": "https://news.google.com/rss/search?q=AeroVironment+twitter+announcement&hl=en-US&gl=US&ceid=US:en"},
    {"handle": "AndurilIndustries","name": "Anduril Industries","url": "https://news.google.com/rss/search?q=Anduril+Industries+twitter+drone&hl=en-US&gl=US&ceid=US:en"},
    {"handle": "DJIGlobal",        "name": "DJI Global",        "url": "https://news.google.com/rss/search?q=DJI+drone+announcement+twitter&hl=en-US&gl=US&ceid=US:en"},
    {"handle": "DroneLife",        "name": "DroneLife",         "url": "https://dronelife.com/feed/"},
    {"handle": "DroneDJ",          "name": "DroneDJ",           "url": "https://dronedj.com/feed/"},
    {"handle": "CommercialUAV",    "name": "Commercial UAV News","url": "https://www.suasnews.com/feed/"},
    {"handle": "ShieldAI",         "name": "Shield AI",         "url": "https://news.google.com/rss/search?q=Shield+AI+drone+autonomous&hl=en-US&gl=US&ceid=US:en"},
]

# Top 10 autonomous drone company websites (press/news pages)
COMPANY_WEBSITES = [
    {"name": "Skydio",        "url": "https://www.skydio.com/blog",           "selector": "article"},
    {"name": "Zipline",       "url": "https://www.zipline.com/press",         "selector": "article"},
    {"name": "Wing",          "url": "https://wing.com/news/",                "selector": "article"},
    {"name": "AeroVironment", "url": "https://www.avinc.com/news",            "selector": "article, .news-item"},
    {"name": "Anduril",       "url": "https://www.anduril.com/article/",      "selector": "article"},
    {"name": "Percepto",      "url": "https://percepto.co/blog/",             "selector": "article"},
    {"name": "Joby Aviation", "url": "https://www.jobyaviation.com/news/",    "selector": "article"},
    {"name": "Shield AI",     "url": "https://shield.ai/news/",               "selector": "article, .news-card"},
    {"name": "Autel Robotics","url": "https://www.autelrobotics.com/blog/",   "selector": "article"},
    {"name": "Ondas Holdings","url": "https://www.ondas.com/news",            "selector": "article, .news-item"},
]

# RSS feeds: top drone news outlets (covers top 20 companies' press releases too)
RSS_FEEDS = [
    {"name": "DroneDJ",                    "url": "https://dronedj.com/feed/"},
    {"name": "DroneLife",                  "url": "https://dronelife.com/feed/"},
    {"name": "Commercial UAV News",        "url": "https://www.commercialuavnews.com/feed"},
    {"name": "sUAS News",                  "url": "https://www.suasnews.com/feed/"},
    {"name": "Unmanned Systems Technology","url": "https://www.unmannedsystemstechnology.com/feed/"},
    {"name": "Unmanned Airspace",          "url": "https://www.unmannedairspace.info/feed/"},
    {"name": "The Drone Girl",             "url": "https://www.thedronegirl.com/feed/"},
    {"name": "UAV Coach",                  "url": "https://uavcoach.com/feed/"},
    {"name": "Defense News - Unmanned",    "url": "https://www.defensenews.com/arc/outboundfeeds/rss/category/unmanned/?outputType=xml"},
    {"name": "Joby Aviation News",         "url": "https://www.jobyaviation.com/news/rss.xml"},
    {"name": "AeroVironment News",         "url": "https://www.avinc.com/rss/news"},
]

# News articles: 20 biggest autonomous drone companies
# Searched via Google News RSS for each company
COMPANY_NEWS_RSS = [
    {"name": "Skydio",          "url": "https://news.google.com/rss/search?q=Skydio+drone&hl=en-US&gl=US&ceid=US:en"},
    {"name": "Zipline",         "url": "https://news.google.com/rss/search?q=Zipline+drone+delivery&hl=en-US&gl=US&ceid=US:en"},
    {"name": "Wing Drone",      "url": "https://news.google.com/rss/search?q=Wing+Alphabet+drone&hl=en-US&gl=US&ceid=US:en"},
    {"name": "AeroVironment",   "url": "https://news.google.com/rss/search?q=AeroVironment+UAV&hl=en-US&gl=US&ceid=US:en"},
    {"name": "Anduril",         "url": "https://news.google.com/rss/search?q=Anduril+drone+autonomous&hl=en-US&gl=US&ceid=US:en"},
    {"name": "DJI",             "url": "https://news.google.com/rss/search?q=DJI+drone+autonomous&hl=en-US&gl=US&ceid=US:en"},
    {"name": "Percepto",        "url": "https://news.google.com/rss/search?q=Percepto+drone&hl=en-US&gl=US&ceid=US:en"},
    {"name": "Joby Aviation",   "url": "https://news.google.com/rss/search?q=Joby+Aviation+drone&hl=en-US&gl=US&ceid=US:en"},
    {"name": "Shield AI",       "url": "https://news.google.com/rss/search?q=Shield+AI+drone&hl=en-US&gl=US&ceid=US:en"},
    {"name": "Autel Robotics",  "url": "https://news.google.com/rss/search?q=Autel+Robotics+drone&hl=en-US&gl=US&ceid=US:en"},
    {"name": "Ondas Holdings",  "url": "https://news.google.com/rss/search?q=Ondas+Holdings+drone&hl=en-US&gl=US&ceid=US:en"},
    {"name": "Draganfly",       "url": "https://news.google.com/rss/search?q=Draganfly+drone&hl=en-US&gl=US&ceid=US:en"},
    {"name": "Parrot Drones",   "url": "https://news.google.com/rss/search?q=Parrot+drone+autonomous&hl=en-US&gl=US&ceid=US:en"},
    {"name": "Swoop Aero",      "url": "https://news.google.com/rss/search?q=Swoop+Aero+drone&hl=en-US&gl=US&ceid=US:en"},
    {"name": "Exyn Technologies","url": "https://news.google.com/rss/search?q=Exyn+Technologies+drone&hl=en-US&gl=US&ceid=US:en"},
    {"name": "General Atomics", "url": "https://news.google.com/rss/search?q=General+Atomics+UAV+drone&hl=en-US&gl=US&ceid=US:en"},
    {"name": "Kratos Defense",  "url": "https://news.google.com/rss/search?q=Kratos+Defense+drone&hl=en-US&gl=US&ceid=US:en"},
    {"name": "Matternet",       "url": "https://news.google.com/rss/search?q=Matternet+drone+delivery&hl=en-US&gl=US&ceid=US:en"},
    {"name": "Xwing",           "url": "https://news.google.com/rss/search?q=Xwing+autonomous+aircraft&hl=en-US&gl=US&ceid=US:en"},
    {"name": "Iris Automation",  "url": "https://news.google.com/rss/search?q=Iris+Automation+drone&hl=en-US&gl=US&ceid=US:en"},
]

# Email settings (configure in .env)
EMAIL_SETTINGS = {
    "smtp_host": "smtp.gmail.com",
    "smtp_port": 587,
    "sender": "",       # Set via env: SENDER_EMAIL
    "password": "",     # Set via env: SENDER_PASSWORD
    "recipients": [],   # Set via env: RECIPIENTS (comma-separated)
    "subject": "Autonomous Drone Daily - {date}",
}

# How many items to show per source in the newsletter
MAX_ITEMS_PER_SOURCE = 3
MAX_AGE_HOURS = 48  # Only include items from the last 48 hours
