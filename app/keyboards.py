from aiogram.types import (ReplyKeyboardMarkup, KeyboardButton,
    InlineKeyboardMarkup, InlineKeyboardButton)

main = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text='Начать перенос')],
    [KeyboardButton(text='О нас'), KeyboardButton(text='Контакты')]
], resize_keyboard=True, input_field_placeholder='Выбери пункт меню.')

transfer_first_step = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Готово', callback_data='next1')]
])

transfer_second_step = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Готово', callback_data='next2')]
])

transfer_third_step = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Готово', callback_data='next3')]
])

transfer_fourth_step = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Готово', callback_data='next4')]
])

transfer_fifth_step = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Готово', callback_data='next5')]
])