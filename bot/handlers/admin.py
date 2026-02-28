from sqlalchemy import func, select

from vkbottle.bot import Message
from vkbottle.dispatch.rules.base import ABCRule
from vkbottle.framework.labeler.bot import BotLabeler

from bot.db.database import (
    add_admin,
    async_session_factory,
    is_admin,
    list_admins,
    list_email_configs,
    remove_admin,
    set_email,
)
from bot.db.models import Appeal

labeler = BotLabeler()


class AdminRule(ABCRule[Message]):
    async def check(self, message: Message) -> bool:
        return await is_admin(message.from_id)


@labeler.message(AdminRule(), text="/admin")
async def cmd_admin_help(message: Message) -> None:
    await message.answer(
        "⚙️ Панель администратора\n\n"
        "Статистика:\n"
        "/stats — обращения по категориям\n\n"
        "Email-адреса:\n"
        "/emails — просмотр всех адресов\n"
        "/email_set <назначение> <email> — изменить адрес\n\n"
        "Администраторы:\n"
        "/admins — список\n"
        "/admin_add <vk_id> — назначить\n"
        "/admin_remove <vk_id> — снять\n"
    )


@labeler.message(AdminRule(), text="/stats")
async def cmd_stats(message: Message) -> None:
    async with async_session_factory() as session:
        rows = await session.execute(
            select(Appeal.category, func.count(Appeal.id).label("cnt"))
            .group_by(Appeal.category)
            .order_by(func.count(Appeal.id).desc())
        )
        results = rows.all()

    if not results:
        await message.answer("Обращений пока нет.")
        return

    total = sum(cnt for _, cnt in results)
    lines = [f"📊 Статистика обращений (всего: {total}):\n"]
    for category, cnt in results:
        lines.append(f"• {category}: {cnt}")
    await message.answer("\n".join(lines))


@labeler.message(AdminRule(), text="/emails")
async def cmd_emails(message: Message) -> None:
    configs = await list_email_configs()
    if not configs:
        await message.answer("Нет настроенных email-адресов.")
        return

    lines = ["📧 Email-адреса по назначениям:\n"]
    for cfg in configs:
        desc = cfg.description or cfg.purpose
        lines.append(f"• {desc} ({cfg.purpose}): {cfg.email}")

    lines.append("\nЧтобы изменить: /email_set <назначение> <email>")
    lines.append("Пример: /email_set payment fin@urfu.ru")
    await message.answer("\n".join(lines))


@labeler.message(AdminRule(), text="/email_set <purpose> <email>")
async def cmd_email_set(message: Message, purpose: str, email: str) -> None:
    ok = await set_email(purpose.strip(), email.strip())
    if ok:
        await message.answer(f"✅ Email для {purpose} обновлён: {email}")
    else:
        configs = await list_email_configs()
        valid = ", ".join(c.purpose for c in configs)
        await message.answer(
            f"❌ Назначение «{purpose}» не найдено.\n"
            f"Доступные: {valid}"
        )


@labeler.message(AdminRule(), text="/admins")
async def cmd_admins(message: Message) -> None:
    admins = await list_admins()
    lines = [f"👤 Администраторы ({len(admins)}):\n"]
    for a in admins:
        source = "из .env" if a.added_by is None else f"добавил {a.added_by}"
        lines.append(f"• VK ID {a.vk_id} ({source})")
    lines.append("\n/admin_add <vk_id> — добавить\n/admin_remove <vk_id> — снять")
    await message.answer("\n".join(lines))


@labeler.message(AdminRule(), text="/admin_add <vk_id>")
async def cmd_admin_add(message: Message, vk_id: str) -> None:
    try:
        target_id = int(vk_id.strip())
    except ValueError:
        await message.answer("❌ Укажите числовой VK ID. Пример: /admin_add 123456789")
        return

    ok = await add_admin(target_id, added_by=message.from_id)
    if ok:
        await message.answer(f"✅ Пользователь {target_id} назначен администратором.")
    else:
        await message.answer(f"ℹ️ Пользователь {target_id} уже является администратором.")


@labeler.message(AdminRule(), text="/admin_remove <vk_id>")
async def cmd_admin_remove(message: Message, vk_id: str) -> None:
    try:
        target_id = int(vk_id.strip())
    except ValueError:
        await message.answer("❌ Укажите числовой VK ID. Пример: /admin_remove 123456789")
        return

    if target_id == message.from_id:
        await message.answer("❌ Нельзя снять с себя права администратора.")
        return

    ok = await remove_admin(target_id)
    if ok:
        await message.answer(f"✅ Пользователь {target_id} удалён из администраторов.")
    else:
        await message.answer(f"ℹ️ Пользователь {target_id} не найден в списке администраторов.")
