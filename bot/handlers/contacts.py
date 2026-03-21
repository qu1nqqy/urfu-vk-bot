from vkbottle.bot import Message
from vkbottle.framework.labeler.bot import BotLabeler

from bot.db.database import save_appeal
from bot.keyboards.main import MAIN_MENU

labeler = BotLabeler()

_TEXT = (
    "Если у Вас не получилось найти ответ на интересующий вопрос, Вы можете посетить "
    "кабинет комиссии ЖБК по адресу Чапаева 20, каб. 204.\n\n"
    "С часами работы комиссии и контактными номерами Вы можете ознакомиться по ссылке:\n"
    "vk.com/poselenie_ineu"
)


@labeler.message(text=["Связаться с сотрудником", "Нет моей проблемы"])
async def handle_contacts(message: Message) -> None:
    await save_appeal(message.from_id, "связаться_с_сотрудником")
    await message.answer(_TEXT, keyboard=MAIN_MENU)
