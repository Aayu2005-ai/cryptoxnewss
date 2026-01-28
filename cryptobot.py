import feedparser
import asyncio
from telegram import Bot
from datetime import datetime

BOT_TOKEN = "8050285443:AAEtFCJPvRjcovjBBYwTMPguQknPMXp4BnQ"
CHANNEL_USERNAME = "@cryptoxnewss"

bot = Bot(token=BOT_TOKEN)

FEEDS = [
    "https://cointelegraph.com/rss",
    "https://www.coindesk.com/arc/outboundfeeds/rss/",
    "https://decrypt.co/feed"
]

POSTED = set()
POST_HOURS = [10, 20]  # 10 AM & 8 PM (IST)

async def post_news():
    for url in FEEDS:
        feed = feedparser.parse(url)
        for entry in feed.entries[:5]:
            if entry.link not in POSTED:
                POSTED.add(entry.link)
                message = (
                    f"📰 *Crypto News Update*\n\n"
                    f"🔹 {entry.title}\n\n"
                    f"🔗 {entry.link}\n\n"
                    f"⚠️ DYOR | Not financial advice"
                )
                await bot.send_message(
                    chat_id=CHANNEL_USERNAME,
                    text=message,
                    parse_mode="Markdown"
                )
                return

async def scheduler():
    last_posted_hour = None
    while True:
        now = datetime.now()
        if now.hour in POST_HOURS and last_posted_hour != now.hour:
            await post_news()
            last_posted_hour = now.hour
        await asyncio.sleep(60)  # check every minute

if __name__ == "__main__":
    asyncio.run(scheduler())
