from vkbottle.bot import Message
from vkbottle.framework.labeler.bot import BotLabeler

from bot.db.database import save_appeal
from bot.keyboards.main import MAIN_MENU
from bot.utils.email import send_email

labeler = BotLabeler()


@labeler.message(text="Нет моей проблемы")
async def handle_fallback(message: Message) -> None:
    await save_appeal(message.from_id, "нет_моей_проблемы")

    body = (
        f"Студент не нашёл нужный раздел в боте и нажал «Нет моей проблемы».\n\n"
        f"VK ID: {message.from_id}\n"
        f"Требуется личная консультация или расширение функционала бота."
    )
    await send_email(
        subject="[ЖБК УрФУ] Нестандартное обращение",
        body=body,
        purpose="fallback",
    )

    await message.answer(
        "📨 Ваше обращение передано ответственному сотруднику ЖБК.\n\n"
        "С вами свяжутся в рабочее время:\n"
        "Пн, Ср: 10:00–13:00 | Пт: 14:00–17:00\n\n"
        "Если вопрос срочный — позвоните: +7 (343) 375-44-44",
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
