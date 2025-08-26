from aiogram.filters import Command, CommandStart
from aiogram.types import Message
from aiogram import Router, F

import app.keyboards as kb

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    welcome_text = f'Привет, {message.from_user.first_name}!\nЭтот бот поможет перенести треки с одного аккаунта Spotify на другой'

    await message.answer(
        text=welcome_text,
        reply_markup=kb.main
    )

@router.message(F.text == 'Контакты')
async def get_contact(message: Message):
    await message.answer('t.me/docsap')

@router.message(F.texr == 'О нас')
async def get_info (message: Message):
    await message.answer('Данный бот позволяет перенести треки и плейлисты с одного аккаунта Spotify на другой.')