from vkbottle.bot import Message
from vkbottle.framework.labeler.bot import BotLabeler

from bot.keyboards.main import MAIN_MENU
from bot.state import dispenser

labeler = BotLabeler()

WELCOME_TEXT = (
    "👋 Здравствуйте! Я бот Жилищно-бытовой комиссии ИнЭУ УрФУ.\n\n"
    "Я помогу вам с вопросами по общежитию. Выберите нужный раздел:"
)

_GREETINGS = [
    "привет", "здравствуйте", "здравствуй", "добрый день", "добрый вечер",
    "доброе утро", "хай", "hi", "hello", "ку", "приветствую",
]


@labeler.message(text=["/start", "начать", "старт", "◀ Главное меню"] + _GREETINGS)
async def cmd_start(message: Message) -> None:
    if await dispenser.get(message.peer_id):
        await dispenser.delete(message.peer_id)
    await message.answer(WELCOME_TEXT, keyboard=MAIN_MENU)
