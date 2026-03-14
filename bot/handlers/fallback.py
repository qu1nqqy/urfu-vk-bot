from vkbottle.bot import Message
from vkbottle.framework.labeler.bot import BotLabeler

from bot.db.database import save_appeal
from bot.keyboards.main import MAIN_MENU

labeler = BotLabeler()


@labeler.message(text="Нет моей проблемы")
async def handle_fallback(message: Message) -> None:
    await save_appeal(message.from_id, "нет_моей_проблемы")

    await message.answer(
        "Если вы не нашли ответ на свой вопрос, вы можете посетить кабинет ЖБК лично:\n\n"
        "📍 Ул. Чапаева 20, каб. 204\n"
        "Понедельник: 14:00–16:00\n"
        "Среда: 10:00–16:00\n"
        "Пятница: 9:00–12:00\n\n"
        "📞 +7 912 691-75-10 (МАХ)\n"
        "ВК: vk.ru/id894975561\n"
        "Тел. 257-01-07 (доб. 103) — Горбунова Галина Анатольевна",
        keyboard=MAIN_MENU,
    )


@labeler.message()
async def handle_unknown(message: Message) -> None:
    """Ловит все необработанные сообщения."""
    import logging
    logging.getLogger(__name__).info(
        "handle_unknown: from_id=%s text=%r peer_id=%s",
        message.from_id, message.text, message.peer_id,
    )
    await message.answer(
        "Я не понял ваш запрос. Воспользуйтесь кнопками меню 👇",
        keyboard=MAIN_MENU,
    )
