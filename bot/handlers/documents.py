from vkbottle.bot import Message
from vkbottle.framework.labeler.bot import BotLabeler

from bot.db.database import save_appeal
from bot.keyboards.main import BACK_TO_MENU, DOCUMENTS_MENU, MAIN_MENU

labeler = BotLabeler()

_INSTRUCTIONS = {
    "Потерял пропуск": (
        "🪪 Утеря студенческого пропуска\n\n"
        "Чтобы получить новый пропуск:\n\n"
        "1. Подойдите к вахтёру вашего общежития.\n"
        "2. Напишите заявление об утере.\n"
        "3. Оплатите изготовление нового пропуска.\n\n"
        "Старый пропуск будет заблокирован автоматически.\n"
        "Новый изготавливается в течение 3–5 рабочих дней."
    ),
    "Сменил паспорт": (
        "📄 Смена паспорта / обновление данных\n\n"
        "После получения нового паспорта необходимо:\n\n"
        "1. Обновить данные у коменданта общежития (предъявить новый паспорт).\n"
        "2. Подать копию нового паспорта в деканат.\n"
        "3. Переоформить студенческий пропуск.\n\n"
        "📍 Деканат ИнЭУ: ГУК-100 | Пн, Ср: 10:00–13:00 | Пт: 14:00–17:00"
    ),
    "Другая ситуация": (
        "📋 Другая ситуация с документами\n\n"
        "Опишите вашу ситуацию напрямую сотруднику ЖБК:\n\n"
        "📍 Каб. ГУК-100\n"
        "🕐 Пн, Ср: 10:00–13:00 | Пт: 14:00–17:00\n\n"
        "Или позвоните: +7 (343) 375-44-44"
    ),
}

_DOCUMENT_BUTTONS = list(_INSTRUCTIONS.keys())


@labeler.message(text="Утеря документов / смена данных")
async def handle_documents_menu(message: Message) -> None:
    await message.answer(
        "📁 Утеря документов / смена данных\n\nЧто у вас случилось?",
        keyboard=DOCUMENTS_MENU,
    )


@labeler.message(text=_DOCUMENT_BUTTONS)
async def handle_document_type(message: Message) -> None:
    text = _INSTRUCTIONS.get(message.text, "")
    category = f"документы_{message.text.lower().replace(' ', '_')}"
    await save_appeal(message.from_id, category)
    await message.answer(text, keyboard=BACK_TO_MENU)
    await message.answer("Вернуться в главное меню:", keyboard=MAIN_MENU)
