import os
from enum import auto

import aiohttp
from vkbottle import BaseStateGroup
from vkbottle.bot import Message
from vkbottle.framework.labeler.bot import BotLabeler

from bot.db.database import save_appeal
from bot.keyboards.main import MAIN_MENU, SETTLEMENT_MENU
from bot.state import dispenser

labeler = BotLabeler()


class SettlementState(BaseStateGroup):
    WAITING_TEMPLATE = auto()


SETTLEMENT_INFO = (
    "🏠 Поселение в общежитие\n\n"
    "Шаг 1. Получение документов:\n"
    "Для впервые заселяющихся: ордер + договор аренды (3 экз.).\n"
    "Для повторного заселения: только ордер.\n"
    "Документы выдаются по расписанию вашего института — подробнее на сайте ИнЭУ: vk.com/poselenie_ineu\n\n"
    "Шаг 2. Медицинское обследование:\n"
    "МСЧ УрФУ: ул. Комсомольская, 59 (пн–пт 8:00–18:00)\n"
    "или Медцентр Новокольцовский: ул. 100-летия Университета, стр. 10 (пн–пт 8:30–17:00)\n\n"
    "Шаг 3. Оплата проживания:\n"
    "pay.urfu.ru\n\n"
    "Подробнее: urfu.ru → «Студентам» → «Социальные вопросы» → «Поселение студентов»\n\n"
    "Выберите нужный шаблон заявления:"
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

_TEMPLATES = {
    "Поселение впервые": (
        os.path.join("data", "Шаблон поселение впервые.docx"),
        "Заявление на поселение впервые",
    ),
    "Одноместное поселение": (
        os.path.join("data", "Шаблон одноместка.docx"),
        "Заявление на одноместное поселение",
    ),
    "Шаблон: переселение": (
        os.path.join("data", "Шаблон переселение.docx"),
        "Заявление о переселении",
    ),
}


@labeler.message(text="Поселение")
async def handle_settlement(message: Message) -> None:
    await save_appeal(message.from_id, "поселение")
    await dispenser.set(message.peer_id, SettlementState.WAITING_TEMPLATE)
    await message.answer(SETTLEMENT_INFO, keyboard=SETTLEMENT_MENU)


@labeler.message(state=SettlementState.WAITING_TEMPLATE)
async def handle_settlement_template(message: Message) -> None:
    await dispenser.delete(message.peer_id)

    if message.text == "◀ Главное меню":
        await message.answer("Главное меню:", keyboard=MAIN_MENU)
        return

    template = _TEMPLATES.get(message.text)
    if template is None:
        await message.answer("Главное меню:", keyboard=MAIN_MENU)
        return

    docx_path, doc_title = template

    if os.path.exists(docx_path):
        upload = await message.ctx_api.docs.get_messages_upload_server(
            type="doc", peer_id=message.peer_id
        )
        with open(docx_path, "rb") as f:
            async with aiohttp.ClientSession() as session:
                resp = await session.post(upload.upload_url, data={"file": f})
                uploaded = await resp.json()

        saved = await message.ctx_api.docs.save(
            file=uploaded["file"], title=doc_title
        )
        attachment = f"doc{saved.doc.owner_id}_{saved.doc.id}"
        await message.answer("Загружаю документ:", attachment=attachment)
        await message.answer(_JBK_INFO, keyboard=MAIN_MENU)
    else:
        await message.answer(
            "⚠️ Шаблон временно недоступен. Обратитесь в ЖБК лично.\n\n" + _JBK_INFO,
            keyboard=MAIN_MENU,
        )
