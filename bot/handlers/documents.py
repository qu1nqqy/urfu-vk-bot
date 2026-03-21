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
    "паспорта на Чапаева 20, каб. 204.\n\n"
    "С часами работы комиссии и контактными номерами Вы можете ознакомиться по ссылке:\n"
    "vk.com/poselenie_ineu"
)


@labeler.message(text="Утеря документов / смена данных")
async def handle_documents(message: Message) -> None:
    await save_appeal(message.from_id, "утеря_документов")
    await message.answer(_TEXT, keyboard=MAIN_MENU)
