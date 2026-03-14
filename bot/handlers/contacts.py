from vkbottle.bot import Message
from vkbottle.framework.labeler.bot import BotLabeler

from bot.db.database import save_appeal
from bot.keyboards.main import MAIN_MENU

labeler = BotLabeler()

_TEXT = (
    "Если у Вас не получилось найти ответ на интересующий вопрос, Вы можете посетить "
    "кабинет комиссии ЖБК по адресу Чапаева 20, каб. 204 в часы работы ЖБК.\n\n"
    "🕐 График работы комиссии:\n"
    "— понедельник: 14:00–16:00\n"
    "— среда: 10:00–16:00\n"
    "— пятница: 9:00–12:00\n\n"
    "📞 Задать вопрос можно специалисту ЖБК:\n"
    "+7 912 691-75-10 (МАХ)\n"
    "ВК: vk.ru/id894975561\n"
    "Тел. 257-01-07 (доб. 103) — Горбунова Галина Анатольевна"
)


@labeler.message(text=["Связаться с сотрудником", "Нет моей проблемы"])
async def handle_contacts(message: Message) -> None:
    await save_appeal(message.from_id, "связаться_с_сотрудником")
    await message.answer(_TEXT, keyboard=MAIN_MENU)
