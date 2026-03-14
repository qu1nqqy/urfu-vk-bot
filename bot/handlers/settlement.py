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


_STEP1 = (
    "🏠 Поселение в общежитие\n\n"
    "Шаг 1. Получение документов\n\n"
    "Для впервые проживающих в УрФУ необходимы:\n"
    "• выписка из отчёта жилищного комитета университета (ордер)\n"
    "• договор аренды жилья в общежитии (3 экземпляра)\n\n"
    "Резидентам общежитий УрФУ необходим:\n"
    "• только ордер\n\n"
    "Информация о месте и времени выдачи документов — на странице вашего института:\n\n"
    "ИНэУ — vk.com/poselenie_ineu\n"
    "УГИ — vk.com/urgi_hostel\n"
    "ИЕНиМ — vk.com/poselenie_ien_urfu\n"
    "ИФКСиМП — vk.com/poselenifksimp\n"
    "ИНМТ — vk.com/poselinmt\n"
    "ХТИ — vk.com/hti_urfu\n"
    "ИРИТ-РТФ — vk.com/housertf\n"
    "ИСА — vk.com/isa_urfu\n"
    "ФТИ — vk.com/profburo_fti\n"
    "ИнФО — vk.com/info_urfu\n"
    "УралЭНИН — t.me/enin_poselenie\n"
    "УПИШ — vk.com/upish_urfu\n\n"
    "Иностранные обучающиеся из стран «дальнего» зарубежья (вне зависимости от института "
    "и курса), а также из стран «ближнего» зарубежья по квоте МНиВО — получают документы "
    "от Центра адаптации иностранных обучающихся УрФУ.\n"
    "Часы работы: Пн–Пт 10:00–16:00, обед 12:30–13:00"
)

_STEP2 = (
    "Шаг 2. Медицинское обследование\n\n"
    "Подойдите в регистратуру МСЧ УрФУ:\n"
    "📍 Ул. Комсомольская, 59 (пн–пт 8:00–18:00)\n\n"
    "или в Медцентр Новокольцовский:\n"
    "📍 Ул. 100-летия Университета, стр. 10 (пн–пт 8:30–17:00)\n\n"
    "При себе иметь:\n"
    "• Паспорт и его ксерокопию\n"
    "• СНИЛС и его ксерокопию (для граждан РФ)\n"
    "• Полис ОМС и его ксерокопию (для граждан РФ)\n"
    "• Прививочный сертификат (АДСМ, краснуха, паротит, корь, гепатит В, туберкулёз; "
    "при отсутствии прививок — можно сделать в МСЧ УрФУ)\n"
    "• Флюорография: для граждан РФ — за последние 11 месяцев; "
    "для иностранных граждан — не позднее 6 месяцев до обследования (можно сделать в МСЧ УрФУ)\n"
    "• Полис ДМС (для иностранных граждан)\n"
    "• Карту медосмотра (впервые заселяющимся — выдают в МСЧ; "
    "студентам старших курсов — забрать у заведующего общежитием)"
)

_STEP3 = (
    "Шаг 3. Оплата проживания\n\n"
    "Оплата производится по ссылке: pay.urfu.ru\n\n"
    "Подробнее на сайте: urfu.ru → «Студентам» → «Социальные вопросы» → «Поселение студентов»\n\n"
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
    await message.answer(_STEP1)
    await message.answer(_STEP2)
    await message.answer(_STEP3, keyboard=SETTLEMENT_MENU)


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
