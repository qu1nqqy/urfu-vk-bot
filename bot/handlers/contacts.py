from vkbottle.bot import Message
from vkbottle.framework.labeler.bot import BotLabeler

from bot.db.database import save_appeal
from bot.keyboards.main import DORM_SELECT, MAIN_MENU

labeler = BotLabeler()

DORM_CONTACTS: dict[str, dict] = {
    "Общежитие №1": {
        "address": "ул. Мира, 28",
        "phone": "+7 (343) 375-40-01",
        "hours": "Пн–Пт: 8:00–20:00, Сб: 9:00–17:00",
        "head": "Иванова Мария Петровна",
    },
    "Общежитие №2": {
        "address": "ул. Мира, 30",
        "phone": "+7 (343) 375-40-02",
        "hours": "Пн–Пт: 8:00–20:00, Сб: 9:00–17:00",
        "head": "Петров Алексей Иванович",
    },
    "Общежитие №3": {
        "address": "ул. Комсомольская, 15",
        "phone": "+7 (343) 375-40-03",
        "hours": "Пн–Пт: 8:00–20:00",
        "head": "Сидорова Елена Николаевна",
    },
    "Общежитие №4": {
        "address": "ул. Студенческая, 1",
        "phone": "+7 (343) 375-40-04",
        "hours": "Пн–Пт: 9:00–18:00",
        "head": "Козлов Дмитрий Сергеевич",
    },
    "Общежитие №5": {
        "address": "пр. Ленина, 51",
        "phone": "+7 (343) 375-40-05",
        "hours": "Пн–Пт: 9:00–18:00",
        "head": "Новикова Ирина Владимировна",
    },
    "Общежитие №6": {
        "address": "ул. Куйбышева, 48",
        "phone": "+7 (343) 375-40-06",
        "hours": "Пн–Пт: 8:00–20:00, Сб: 10:00–16:00",
        "head": "Морозов Андрей Викторович",
    },
}

_DORM_KEYS = list(DORM_CONTACTS.keys())


@labeler.message(text="Связаться с сотрудником")
async def handle_contacts_start(message: Message) -> None:
    await message.answer(
        "📞 Связаться с сотрудником\n\nВыберите ваше общежитие:",
        keyboard=DORM_SELECT,
    )


@labeler.message(text=_DORM_KEYS)
async def handle_dorm_contact(message: Message) -> None:
    info = DORM_CONTACTS.get(message.text)
    if not info:
        return

    await save_appeal(message.from_id, f"контакты_{message.text}")

    text = (
        f"📍 {message.text}\n\n"
        f"🏠 Адрес: {info['address']}\n"
        f"📞 Телефон: {info['phone']}\n"
        f"🕐 Часы работы: {info['hours']}\n"
        f"👤 Комендант: {info['head']}"
    )
    await message.answer(text, keyboard=MAIN_MENU)
