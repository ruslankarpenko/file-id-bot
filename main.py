from aiogram import Bot, Dispatcher, types
from aiogram.enums import ParseMode
from aiogram.filters import Command
import asyncio
import os
import html

# Налаштування
API_TOKEN = os.getenv('API_TOKEN', '7789317696:AAETvVVSo2YKYwwycFPZLIvxrOMh0JMEy1A')
bot = Bot(token=API_TOKEN)
dp = Dispatcher()

def escape_html_text(text):
    """Екранує HTML символи"""
    if text is None:
        return "Немає"
    return html.escape(str(text))

@dp.message(lambda message: message.content_type in [
    "animation", "audio", "document", "photo", 
    "sticker", "video", "voice"
])
async def handle_media(message: types.Message):
    """Обробляє всі типи медіафайлів і показує їх file_id"""
    
    file_info = {
        "Тип контенту": message.content_type,
        "file_id": None,
        "Додаткова інформація": ""
    }
    
    if message.animation:
        file_info["file_id"] = message.animation.file_id
        duration = escape_html_text(message.animation.duration)
        file_info["Додаткова інформація"] = f"Тривалість: {duration}с"
        
    elif message.audio:
        file_info["file_id"] = message.audio.file_id
        duration = escape_html_text(message.audio.duration)
        title = escape_html_text(message.audio.title)
        file_info["Додаткова інформація"] = f"Тривалість: {duration}с, Назва: {title}"
        
    elif message.document:
        file_info["file_id"] = message.document.file_id
        file_name = escape_html_text(message.document.file_name)
        file_info["Додаткова інформація"] = f"Ім'я файлу: {file_name}"
        
    elif message.photo:
        file_info["file_id"] = message.photo[-1].file_id
        file_info["Додаткова інформація"] = f"Розміри: {len(message.photo)} варіантів"
        
    elif message.sticker:
        file_info["file_id"] = message.sticker.file_id
        set_name = escape_html_text(message.sticker.set_name)
        file_info["Додаткова інформація"] = f"Набір: {set_name}"
        
    elif message.video:
        file_info["file_id"] = message.video.file_id
        duration = escape_html_text(message.video.duration)
        file_size = escape_html_text(message.video.file_size)
        file_info["Додаткова інформація"] = f"Тривалість: {duration}с, Розмір: {file_size} байт"
        
    elif message.voice:
        file_info["file_id"] = message.voice.file_id
        duration = escape_html_text(message.voice.duration)
        file_info["Додаткова інформація"] = f"Тривалість: {duration}с"
    
    safe_file_id = escape_html_text(file_info['file_id'])
    
    response = (
        f"<b>📁 Інформація про файл:</b>\n\n"
        f"• <b>Тип:</b> {file_info['Тип контенту']}\n"
        f"• <b>file_id:</b> <code>{safe_file_id}</code>\n"
        f"• <b>Додатково:</b> {file_info['Додаткова інформація']}\n\n"
        f"💡 <b>Скопіюй file_id для використання в коді</b>"
    )
    
    await message.answer(response, parse_mode=ParseMode.HTML)

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    """Команда старт"""
    help_text = (
        "<b>🤖 Бот для отримання file_id</b>\n\n"
        "Просто надішліть будь-який файл (аудіо, відео, гіфку, стікер, документ, фото, голосове) "
        "і я покажу його file_id для використання в вашому боті.\n\n"
        "<b>📍 Як використовувати:</b>\n"
        "1. Надішліть файл\n"
        "2. Скопіюйте file_id\n"
        "3. Використовуйте у коді вашого бота"
    )
    await message.answer(help_text, parse_mode=ParseMode.HTML)

async def main():
    print("Бот запущений! Надішліть файл щоб отримати file_id...")
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())