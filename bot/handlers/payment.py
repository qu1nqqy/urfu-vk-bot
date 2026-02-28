from vkbottle.bot import Message
from vkbottle.framework.labeler.bot import BotLabeler

from bot.db.database import get_email_raw, save_appeal
from bot.keyboards.main import MAIN_MENU
from bot.utils.email import send_email

labeler = BotLabeler()


@labeler.message(text="Оплата и задолженность")
async def handle_payment(message: Message) -> None:
    await save_appeal(message.from_id, "оплата_задолженность")

    email = await get_email_raw("payment")
    email_display = email if email else "не настроен (обратитесь к администратору)"

    await message.answer(
        "💳 Оплата и задолженность\n\n"
        "Информацию об оплате можно посмотреть в личном кабинете обучающегося УрФУ.\n\n"
        "По вопросам задолженности обращайтесь напрямую к ответственному сотруднику:\n\n"
        f"📧 {email_display}\n\n"
        "В письме укажите:\n"
        "— ФИО (полностью)\n"
        "— Номер комнаты и общежития\n"
        "— Суть вопроса",
        keyboard=MAIN_MENU,
    )

    await send_email(
        subject="[ЖБК УрФУ] Обращение по задолженности",
        body=f"Студент (VK ID: {message.from_id}) обратился по вопросу оплаты/задолженности.",
        purpose="payment",
    )
