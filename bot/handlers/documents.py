from vkbottle.bot import Message
from vkbottle.framework.labeler.bot import BotLabeler

from bot.db.database import save_appeal
from bot.keyboards.main import MAIN_MENU

labeler = BotLabeler()

_TEXT = (
    "При утере документов используется стандартная форма заявления с добавлением "
    "следующей просьбы: выдать дубликат договора / ордера / дополнительного соглашения. "
    "Кроме того, потребуется ФИО студента, номер общежития и комната.\n\n"
    "При необходимости смены паспортных данных Вам необходимо лично принести копию "
    "паспорта на Чапаева 20, каб. 204 в часы работы ЖБК.\n\n"
    "График работы комиссии:\n"
    "— понедельник: 14:00–16:00\n"
    "— среда: 10:00–16:00\n"
    "— пятница: 9:00–12:00\n\n"
    "Задать вопрос можно специалисту ЖБК в МАХ: +79126917510, "
    "личных сообщениях ВКонтакте: vk.ru/id894975561 "
    "и по тел. 257-01-07 (доб. 103) (Горбунова Галина Анатольевна)"
)


@labeler.message(text="Утеря документов / смена данных")
async def handle_documents(message: Message) -> None:
    await save_appeal(message.from_id, "утеря_документов")
    await message.answer(_TEXT, keyboard=MAIN_MENU)
