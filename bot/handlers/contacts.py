from vkbottle.bot import Message
from vkbottle.framework.labeler.bot import BotLabeler

from bot.db.database import save_appeal
from bot.keyboards.main import MAIN_MENU

labeler = BotLabeler()


@labeler.message(text="Связаться с сотрудником")
async def handle_contacts(message: Message) -> None:
    await save_appeal(message.from_id, "связаться_с_сотрудником")
    await message.answer(
        "📞 Связаться с сотрудником ЖБК\n\n"
        "Жилищная комиссия ИнЭУ принимает студентов очно:\n"
        "Понедельник: 14:00–16:00\n"
        "Среда: 10:00–16:00\n"
        "Пятница: 9:00–12:00\n"
        "📍 Ул. Чапаева 20, каб. 204\n\n"
        "📞 +7 912 691-75-10 (МАХ)\n"
        "ВК: vk.ru/id894975561\n"
        "Тел. 257-01-07 (доб. 103) — Горбунова Галина Анатольевна",
        keyboard=MAIN_MENU,
    )
