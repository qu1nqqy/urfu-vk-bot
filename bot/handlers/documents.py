from vkbottle.bot import Message
from vkbottle.framework.labeler.bot import BotLabeler

from bot.db.database import save_appeal
from bot.keyboards.main import BACK_TO_MENU, DOCUMENTS_MENU, MAIN_MENU

labeler = BotLabeler()

_JBK_CONTACTS = (
    "📍 Ул. Чапаева 20, каб. 204\n"
    "🕐 Пн: 14:00–16:00 | Ср: 10:00–16:00 | Пт: 9:00–12:00\n\n"
    "📞 +7 912 691-75-10 (МАХ)\n"
    "ВК: vk.ru/id894975561\n"
    "Тел. 257-01-07 (доб. 103) — Горбунова Галина Анатольевна"
)

_INSTRUCTIONS = {
    "Утеря документов": (
        "📄 Утеря документов (договор / ордер / доп. соглашение)\n\n"
        "Для получения дубликата используется стандартная форма заявления "
        "с просьбой: «выдать дубликат договора / ордера / дополнительного соглашения».\n\n"
        "В заявлении укажите:\n"
        "— ФИО (полностью)\n"
        "— Номер общежития и комнаты\n\n"
        "Заявление можно принести лично или направить скан специалисту ЖБК.\n\n"
        + _JBK_CONTACTS
    ),
    "Сменил паспорт": (
        "📄 Смена паспортных данных\n\n"
        "Необходимо лично принести копию нового паспорта по адресу:\n"
        "📍 Ул. Чапаева 20, каб. 204 — в часы работы ЖБК.\n\n"
        "График работы комиссии:\n"
        "Пн: 14:00–16:00 | Ср: 10:00–16:00 | Пт: 9:00–12:00\n\n"
        + _JBK_CONTACTS
    ),
    "Другая ситуация": (
        "📋 Другая ситуация с документами\n\n"
        "Обратитесь напрямую к специалисту ЖБК:\n\n"
        + _JBK_CONTACTS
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
