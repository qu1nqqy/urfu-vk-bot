from vkbottle.bot import Message
from vkbottle.framework.labeler.bot import BotLabeler

from bot.keyboards.main import MAIN_MENU

labeler = BotLabeler()


@labeler.message()
async def handle_unknown(message: Message) -> None:
    """Ловит все необработанные сообщения."""
    import logging
    logging.getLogger(__name__).info(
        "handle_unknown: from_id=%s text=%r peer_id=%s",
        message.from_id, message.text, message.peer_id,
    )
    await message.answer(
        "Рад Вас приветствовать! Воспользуйтесь кнопками меню\n "
        "👇",
        keyboard=MAIN_MENU,
    )
