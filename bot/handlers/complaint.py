from enum import auto

from vkbottle import BaseStateGroup
from vkbottle.bot import Message
from vkbottle.framework.labeler.bot import BotLabeler

from bot.db.database import save_appeal
from bot.keyboards.main import BACK_TO_MENU, MAIN_MENU, PHOTO_CONFIRM
from bot.state import dispenser, user_data

labeler = BotLabeler()


class ComplaintState(BaseStateGroup):
    WAITING_TEXT = auto()
    WAITING_PHOTO = auto()


@labeler.message(text="Жалоба или предложение")
async def handle_complaint_start(message: Message) -> None:
    await dispenser.set(message.peer_id, ComplaintState.WAITING_TEXT)
    await message.answer(
        "📝 Жалоба или предложение\n\n"
        "Вы можете задать вопрос, оставить предложение, замечание или высказать мнение "
        "по направлениям деятельности университета.\n\n"
        "Компетентный ответ будет дан в течение 1–2 рабочих дней.\n\n"
        "🔗 Официальная обратная связь УрФУ: urfu.ru/ru/feedback/\n"
        "🔗 Формы заявлений ИнЭУ: fir-urgi.urfu.ru/ru/studentu/formy-zajavlenii/\n\n"
        "Или опишите вашу жалобу / предложение ниже — текст будет передан сотруднику ЖБК:",
        keyboard=BACK_TO_MENU,
    )


@labeler.message(state=ComplaintState.WAITING_TEXT)
async def handle_complaint_text(message: Message) -> None:
    if message.text == "◀ Главное меню":
        await dispenser.delete(message.peer_id)
        user_data.pop(message.peer_id, None)
        await message.answer("Главное меню:", keyboard=MAIN_MENU)
        return

    user_data[message.peer_id] = {"text": message.text}
    await dispenser.set(message.peer_id, ComplaintState.WAITING_PHOTO)
    await message.answer(
        "Текст принят. Если хотите, прикрепите фото (отправьте его следующим сообщением).\n"
        "Или нажмите «Отправить без фото».",
        keyboard=PHOTO_CONFIRM,
    )


@labeler.message(state=ComplaintState.WAITING_PHOTO)
async def handle_complaint_photo(message: Message) -> None:
    if message.text == "◀ Главное меню":
        await dispenser.delete(message.peer_id)
        user_data.pop(message.peer_id, None)
        await message.answer("Главное меню:", keyboard=MAIN_MENU)
        return

    complaint_text = user_data.pop(message.peer_id, {}).get("text", "")
    has_photo = bool(message.attachments)
    photo_note = " (с фото)" if has_photo else ""

    await save_appeal(message.from_id, "жалоба_предложение", complaint_text + photo_note)
    await dispenser.delete(message.peer_id)
    await message.answer(
        "✅ Ваша жалоба/предложение зарегистрирована.\n"
        "Спасибо за обратную связь!",
        keyboard=MAIN_MENU,
    )
