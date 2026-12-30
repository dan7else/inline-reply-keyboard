from aiogram import F, Router, types
from aiogram.filters import Command, CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup

import app.keyboards as kb

router = Router()

@router.message(CommandStart()) 
async def cmd_start(message: types.Message):
    await message.reply(f"Привет! \nТвой айди: {message.from_user.id}\nИмя: {message.from_user.first_name}",
                        reply_markup = await kb.inline_cars())


@router.message(Command("help"))
async def cmd_help(message: types.Message):
    await message.answer("Эт команда /help")

@router.message(F.text == "как дела?")
async def how_are_you(message: types.Message):
    await message.answer("all good")
