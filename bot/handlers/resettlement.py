import os
from enum import auto

import aiohttp
from vkbottle import BaseStateGroup, Keyboard, KeyboardButtonColor, Text
from vkbottle.bot import Message
from vkbottle.framework.labeler.bot import BotLabeler

from bot.db.database import save_appeal
from bot.keyboards.main import MAIN_MENU
from bot.state import dispenser

labeler = BotLabeler()


class ResettlementState(BaseStateGroup):
    WAITING_CONFIRM = auto()


RESETTLEMENT_INFO = (
    "🏠 Переселение\n\n"
    "Для переселения в другую комнату или общежитие:\n\n"
    "1. Заполнить заявление по форме.\n"
    "2. Передать его коменданту на подпись.\n"
    "3. Подписать в Управлении эксплуатационного хозяйства.\n"
    "4. Передать (выслать) скан заявления в ЖБК.\n"
    "5. Дождаться решения (1–5 рабочих дней).\n\n"
    "ЖБК принимает решение о переселении 1–2 раза в месяц.\n\n"
    "Хотите получить шаблон заявления?"
)

_CONFIRM_KB = (
    Keyboard(one_time=True)
    .add(Text("Да, загрузить шаблон"), color=KeyboardButtonColor.POSITIVE)
    .row()
    .add(Text("◀ Главное меню"), color=KeyboardButtonColor.NEGATIVE)
).get_json()

DOCX_PATH = os.path.join("data", "zayavlenie.docx")


@labeler.message(text="Переселение")
async def handle_resettlement(message: Message) -> None:
    await save_appeal(message.from_id, "переселение")
    await dispenser.set(message.peer_id, ResettlementState.WAITING_CONFIRM)
    await message.answer(RESETTLEMENT_INFO, keyboard=_CONFIRM_KB)


@labeler.message(state=ResettlementState.WAITING_CONFIRM)
async def handle_resettlement_confirm(message: Message) -> None:
    await dispenser.delete(message.peer_id)

    if message.text == "◀ Главное меню":
        await message.answer("Главное меню:", keyboard=MAIN_MENU)
        return

    if message.text != "Да, загрузить шаблон":
        await message.answer("Главное меню:", keyboard=MAIN_MENU)
        return

    if os.path.exists(DOCX_PATH):
        doc = await message.ctx_api.docs.get_messages_upload_server(
            type="doc", peer_id=message.peer_id
        )
        with open(DOCX_PATH, "rb") as f:
            async with aiohttp.ClientSession() as session:
                resp = await session.post(doc.upload_url, data={"file": f})
                uploaded = await resp.json()

        saved = await message.ctx_api.docs.save(
            file=uploaded["file"], title="Заявление о переселении"
        )
        attachment = f"doc{saved.doc.owner_id}_{saved.doc.id}"
        await message.answer("Загружаю документ:", attachment=attachment, keyboard=MAIN_MENU)
    else:
        await message.answer(
            "⚠️ Шаблон заявления временно недоступен.\n"
            "Обратитесь в ЖБК лично для получения бланка.\n\n"
            "📍 Каб. ГУК-100 | Пн, Ср: 10:00–13:00 | Пт: 14:00–17:00",
            keyboard=MAIN_MENU,
        )
