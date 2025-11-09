import asyncio
import logging
import os
import random
import sys

import database_control
import keyboards as kb

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message

from apscheduler.schedulers.asyncio import AsyncIOScheduler

from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

TOKEN = os.getenv("TOKEN")

LIMIT_PER_DAY = 5
POINT_PER_WORD = 5

dp = Dispatcher()
bot = Bot(token=TOKEN)
db = database_control


class Answer(StatesGroup):
    ANSWER = State()


@dp.message(Command('start'))
async def start_command(m: Message) -> None:
    await m.answer(
        "👋 Привіт!\n"
        "Я твій помічник для вивчення англійських слів 🇬🇧\n\n"
        "Обери, що хочеш зробити далі:",
        reply_markup=kb.main_kb
    )
    await db.add_user(m.from_user.id)


@dp.message(F.text.lower() == "статистика")
async def statistic_command(m: Message):
    user_id = m.from_user.id
    points = await db.get_const(user_id, "points")
    level = await db.get_const(user_id, "level")
    limit = await db.get_const(user_id, "daily_limit")

    await m.answer(
        f"📊 <b>Твоя статистика</b>:\n\n"
        f"⭐ Очки: <b>{points}</b>\n"
        f"🏅 Рівень: <b>{level}</b>\n"
        f"🕒 Ліміт на сьогодні: <b>{limit}/{LIMIT_PER_DAY}</b>\n\n"
        f"Продовжуй у тому ж дусі! 💪",
        reply_markup=kb.main_kb,
        parse_mode="HTML"
    )


@dp.message(F.text.lower() == "учить слова")
async def learn_words_command(m: Message, state: FSMContext):
    user_id = m.from_user.id
    limit = await db.get_const(user_id, "daily_limit")

    if limit >= LIMIT_PER_DAY:
        await m.answer(
            "⏰ Ти вже досяг сьогоднішнього ліміту! Відпочинь, а завтра продовжимо 💫"
        )
        await state.clear()
        return

    r = random.Random()
    cur_ind = r.randint(1, 418)
    words = await db.get_words(cur_ind)
    shum = []

    for i in range(3):
        t = await db.get_words(r.randint(1, 418))
        shum.append(t[1])

    await state.update_data(current_word=words[1])
    await m.answer(
        f"🧠 Як перекладається слово <b>{words[0]}</b>?",
        reply_markup=await kb.gen_kb(words[1], shum),
        parse_mode="HTML"
    )
    await state.set_state(Answer.ANSWER)


@dp.message(Answer.ANSWER)
async def answer(m: Message, state: FSMContext):
    user_data = await state.get_data()
    correct_word = user_data["current_word"].lower()

    if correct_word.lower() == m.text.lower():
        await m.answer(
            f"🎉 Правильно! Молодець!\n"
            f"✨ Ти отримуєш <b>+{POINT_PER_WORD} балів!</b> 🌟",
            reply_markup=kb.main_kb,
            parse_mode="HTML"
        )
        await db.add_to_const(m.from_user.id, "points", POINT_PER_WORD)
    else:
        await m.answer(
            f"❌ Не зовсім так...\n"
            f"✅ Правильна відповідь: <b>{correct_word}</b>\n"
            f"Не переймайся — наступного разу точно вийде 😉",
            reply_markup=kb.main_kb,
            parse_mode="HTML"
        )

    await db.add_to_const(m.from_user.id, "daily_limit", 1)
    await state.clear()


async def on_startup(_):
    scheduler = AsyncIOScheduler(timezone="Europe/Kiev")
    scheduler.add_job(db.reset_data, 'cron', hour=0, minute=0)
    scheduler.start()


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
