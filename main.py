import asyncio
import logging
import os
from pyrogram import Client

logging.basicConfig(
    format="%(asctime)s - %(levelname)s - %(message)s", level=logging.INFO
)

# خواندن اطلاعات حساس از متغیرهای محیطی سرور (Railway)
API_ID = int(os.environ.get("API_ID"))
API_HASH = os.environ.get("API_HASH")
CHAT_ID = int(os.environ.get("CHAT_ID"))
SESSION_STRING = os.environ.get("SESSION_STRING")

# راه‌اندازی سلف‌بات با استفاده از سشن متنی
app = Client(
    "meow_self", 
    api_id=API_ID, 
    api_hash=API_HASH, 
    session_string=SESSION_STRING
)

async def send_periodic_message():
    async with app:
        logging.info("سلف‌بات روی سرور Railway با موفقیت روشن شد.")
        while True:
            try:
                await app.send_message(chat_id=CHAT_ID, text="میو")
                logging.info("پیام 'میو' ارسال شد.")
            except Exception as e:
                logging.error(f"خطا: {e}")
            
            await asyncio.sleep(300) # ۵ دقیقه

if __name__ == "__main__":
    asyncio.run(send_periodic_message())
