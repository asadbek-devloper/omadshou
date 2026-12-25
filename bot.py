import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import WebAppInfo, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from dotenv import load_dotenv
from database import create_tables, add_user, use_spin
import asyncio

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
WEBAPP_URL = os.getenv("WEBAPP_URL")

dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: types.Message):

    add_user(
        message.from_user.id,
        message.from_user.username
    )

    if not WEBAPP_URL:
        await message.answer("WEBAPP_URL sozlanmagan. .env faylini tekshiring.")
        return
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🎡 O‘yinni ochish", web_app=WebAppInfo(url=WEBAPP_URL))]
    ])
    await message.answer(
        "🎉 <b>OMAD SHOU</b>\n\nMini ilovani ochish uchun quyidagi tugmani bosing.",
        reply_markup=keyboard
    )

async def main():
    create_tables()

    if not TOKEN:
        raise RuntimeError("BOT_TOKEN .env faylida ko‘rsatilmagan")
    bot = Bot(TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
