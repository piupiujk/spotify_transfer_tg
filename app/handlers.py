from aiogram.filters import Command, CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram import Router, F

import app.keyboards as kb

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    welcome_text = (f'Привет, {message.from_user.first_name}!\n'
                    f'Этот бот поможет перенести треки с одного аккаунта Spotify на другой\n\n'
                    f'Выберите действие')

    await message.answer(
        text=welcome_text,
        reply_markup=kb.main
    )

@router.message(F.text == 'Начать перенос')
async def start_transfer(message: Message):
    await message.answer(text='Перейдите на https://developer.spotify.com/dashboard/\n'
                         'Создайте новое приложение\n'
                         'В настройках приложения добавьте http://127.0.0.1:8888/callback в Redirect URIs\n'
                         'Нажмите готово',
                         reply_markup=kb.transfer_first_step)

@router.message(F.text == 'Контакты')
async def get_contact(message: Message):
    await message.answer('t.me/docsap')

@router.message(F.text == 'О нас')
async def get_info (message: Message):
    await message.answer('Данный бот позволяет перенести треки и плейлисты с одного аккаунта Spotify на другой.')

@router.message(F.text == 'Меню')
async def get_menu(message: Message):
    await message.answer(text='Выберите действие', reply_markup=kb.main)

@router.callback_query(F.data == 'menu')
async def cb_menu(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer(text='Выберите действие', reply_markup=kb.main)

@router.callback_query(F.data == 'next1')
async def cb_next1(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer(text='Введите Client ID с этого сайта\n\n'
                                       'Нажмите готово', reply_markup=kb.transfer_second_step)

@router.callback_query(F.data == 'next2')
async def cb_next2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer(text='Введите Client Secret с этого сайта\n\n'
                                       'Нажмите готово', reply_markup=kb.transfer_third_step)

@router.callback_query(F.data == 'next3')
async def cb_next3(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer(text='Введите username СТАРОГО аккаунта\n'
                                       '(а лучше уникальный номер)\n\n'
                                       'Нажмите готово', reply_markup=kb.transfer_fourth_step)

@router.callback_query(F.data == 'next4')
async def cb_next4(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer(text='Введите username НОВОГО аккаунта\n'
                                       '(а лучше уникальный номер)\n\n'
                                       'Нажмите готово', reply_markup=kb.transfer_fifth_step)

@router.callback_query(F.data == 'next5')
async def cb_next5(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer(text='Начинаем перенос...')