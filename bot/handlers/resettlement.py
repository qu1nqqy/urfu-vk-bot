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
    "Переселение внутри корпуса:\n"
    "Заявление на имя председателя Комиссии + виза заведующего общежитием.\n\n"
    "Переселение между корпусами:\n"
    "Заявление + визы заведующих обоими общежитиями.\n"
    "Для иностранных граждан — дополнительно визировать договор в ЦМСМиР.\n\n"
    "Подробнее: campus.urfu.ru → «Проживающим в общежитии» → «Переселение»\n\n"
    "Хотите получить шаблон заявления о переселении?"
)

_JBK_INFO = (
    "📋 Жилищная комиссия ИнЭУ принимает заявления очно:\n"
    "Понедельник: 14:00–16:00\n"
    "Среда: 10:00–16:00\n"
    "Пятница: 9:00–12:00\n"
    "📍 Ул. Чапаева 20, каб. 204\n\n"
    "Сбор заявлений — с 1 по 14 числа каждого месяца.\n"
    "Скан можно направить специалисту ЖБК в ВК: vk.ru/id894975561\n\n"
    "📞 Вопросы и статус документов:\n"
    "+7 912 691-75-10 (МАХ)\n"
    "ВК: vk.ru/id894975561\n"
    "Тел. 257-01-07 (доб. 103) — Горбунова Галина Анатольевна"
)

_CONFIRM_KB = (
    Keyboard(one_time=True)
    .add(Text("Да, загрузить шаблон"), color=KeyboardButtonColor.POSITIVE)
    .row()
    .add(Text("◀ Главное меню"), color=KeyboardButtonColor.NEGATIVE)
).get_json()

DOCX_PATH = os.path.join("data", "Шаблон переселение.docx")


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
        await message.answer("Загружаю документ:", attachment=attachment)
        await message.answer(_JBK_INFO, keyboard=MAIN_MENU)
    else:
        await message.answer(
            "⚠️ Шаблон временно недоступен. Обратитесь в ЖБК лично.\n\n" + _JBK_INFO,
            keyboard=MAIN_MENU,
        )
