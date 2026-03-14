from vkbottle.bot import Message
from vkbottle.framework.labeler.bot import BotLabeler

from bot.db.database import save_appeal
from bot.keyboards.main import MAIN_MENU

labeler = BotLabeler()


@labeler.message(text="Оплата и задолженность")
async def handle_payment(message: Message) -> None:
    await save_appeal(message.from_id, "оплата_задолженность")

    await message.answer(
        "💳 Оплата и задолженность\n\n"
        "Задолженность по оплате можно проверить в личном кабинете студента УрФУ:\n"
        "istudent.urfu.ru → «Документы и Финансы» → «Платежи и задолженности»\n\n"
        "📌 Контакты бухгалтерии:\n\n"
        "Отдел технологического сопровождения учёта:\n"
        "📍 Ул. Мира, 19, ауд. Э-222\n"
        "📞 +7 (343) 375-93-03\n"
        "📧 s.v.serebrennikov@urfu.ru\n\n"
        "Финансово-расчётный отдел:\n"
        "📍 Ул. Мира, 19, ауд. ГУК-200\n"
        "📞 +7 (343) 374-54-76\n"
        "📧 e.v.sirazetdinova@urfu.ru\n\n"
        "Отдел многофункциональных услуг:\n"
        "📍 Ул. Мира, 19, ауд. И-124\n"
        "📞 +7 (343) 375-93-26\n"
        "📧 esudalova@urfu.ru",
        keyboard=MAIN_MENU,
    )
