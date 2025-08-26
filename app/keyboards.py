from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text='Начать перенос')],
    [KeyboardButton(text='О нас'), KeyboardButton(text='Контакты')]
], resize_keyboard=True, input_field_placeholder='Выбери пункт меню.')