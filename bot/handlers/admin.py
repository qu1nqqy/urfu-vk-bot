from sqlalchemy import func, select

from vkbottle.bot import Message
from vkbottle.dispatch.rules.base import ABCRule
from vkbottle.framework.labeler.bot import BotLabeler

from bot.db.database import (
    add_admin,
    async_session_factory,
    is_admin,
    list_admins,
    remove_admin,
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
