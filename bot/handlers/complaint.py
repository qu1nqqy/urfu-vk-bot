from vkbottle.bot import Message
from vkbottle.framework.labeler.bot import BotLabeler

from bot.db.database import save_appeal
from bot.keyboards.main import MAIN_MENU

labeler = BotLabeler()

_TEXT = (
    "Вы можете задать вопрос, оставить предложение, замечание или высказать мнение "
    "по направлениям деятельности университета.\n\n"
    "Компетентный ответ будет дан в течение 1–2 рабочих дней.\n\n"
    "🔗 Официальная обратная связь УрФУ: urfu.ru/ru/feedback/\n"
    "🔗 Формы заявлений ИнЭУ: fir-urgi.urfu.ru/ru/studentu/formy-zajavlenii/"
)


@labeler.message(text="Жалоба или предложение")
async def handle_complaint(message: Message) -> None:
    await save_appeal(message.from_id, "жалоба_предложение")
    await message.answer(_TEXT, keyboard=MAIN_MENU)
