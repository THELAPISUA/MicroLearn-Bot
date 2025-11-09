from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder

import random

main_kb = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Учить слова")],
    [KeyboardButton(text="Статистика")]
], resize_keyboard=True
)


async def gen_kb(current, shum):
    builder = ReplyKeyboardBuilder()
    options = [current] + shum
    random.shuffle(options)
    for i in options:
        builder.button(text=i)
    return builder.as_markup(resize_keyboard=True)
