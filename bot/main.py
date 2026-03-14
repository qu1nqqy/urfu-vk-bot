import logging

from vkbottle.bot import Bot

from bot.config import settings
from bot.db.database import bootstrap_admin, init_db
from bot.state import dispenser as state_dispenser
from bot.handlers import (
    admin,
    complaint,
    contacts,
    documents,
    fallback,
    menu,
    payment,
    resettlement,
    settlement,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)

bot = Bot(token=settings.vk_token, state_dispenser=state_dispenser)

# Порядок важен:
# admin — раньше остальных, чтобы /stats и другие команды не попали в handle_unknown
# fallback — последним (handle_unknown ловит всё)
bot.labeler.load(admin.labeler)
bot.labeler.load(menu.labeler)
bot.labeler.load(settlement.labeler)
bot.labeler.load(resettlement.labeler)
bot.labeler.load(payment.labeler)
bot.labeler.load(complaint.labeler)
bot.labeler.load(documents.labeler)
bot.labeler.load(contacts.labeler)
bot.labeler.load(fallback.labeler)


async def _startup() -> None:
    await init_db()
    if settings.admin_vk_id:
        await bootstrap_admin(settings.admin_vk_id)
        logging.getLogger(__name__).info(
            "Первый администратор: VK ID %s", settings.admin_vk_id
        )


bot.loop_wrapper.on_startup.append(_startup())

_logger = logging.getLogger(__name__)


@bot.on.raw_event("message_new")
async def _debug_raw(event: dict) -> None:
    _logger.info("RAW message_new: %s", event)


def main() -> None:
    bot.run_forever()
