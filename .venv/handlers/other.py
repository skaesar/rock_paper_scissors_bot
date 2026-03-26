from aiogram import Router
from aiogram.types import Message
from lexicon.lexicon import LEXICON_RU

# Инициализируем роутер уровня модуля
other_router = Router()


# Этот хэндлер будет срабатывать на любые ваши сообщения
@other_router.message()
async def send_answer(message: Message):
    await message.answer(text=LEXICON_RU['other_answer'])