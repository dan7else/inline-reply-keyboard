from aiogram.types import (ReplyKeyboardMarkup, KeyboardButton,
                           InlineKeyboardButton, InlineKeyboardMarkup)
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder
main = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text = "Каталог")],
    [KeyboardButton(text = "Корзина"), KeyboardButton(text = "Контакты")]
],
                            resize_keyboard=True,
                            input_field_placeholder="Выберите пункт меню")
cars = ['Mersedes', 'BMW', 'Tesla']
settings = InlineKeyboardMarkup(inline_keyboard =[
    [InlineKeyboardButton(text = "GitHub", url = "https://github.com/dan7else")]
    ])
async def inline_cars():
    keyboard = InlineKeyboardBuilder()
    for car in cars:
        keyboard.add(InlineKeyboardButton(text=car, url = "https://youtube.com"))
    return keyboard.adjust(2).as_markup()