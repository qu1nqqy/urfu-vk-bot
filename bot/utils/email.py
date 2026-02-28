import logging
from email.mime.text import MIMEText

import aiosmtplib

from bot.config import settings

logger = logging.getLogger(__name__)


async def send_email(subject: str, body: str, purpose: str) -> None:
    """Отправляет письмо на email-адрес, соответствующий назначению purpose.

    Адрес получателя берётся из таблицы email_configs по ключу purpose.
    Если адрес не настроен (placeholder или отсутствует) — письмо не отправляется.
    """
    from bot.db.database import get_email  # отложенный импорт во избежание цикла

    recipient = await get_email(purpose)
    if not recipient:
        logger.warning(
            "Email для назначения '%s' не настроен, письмо не отправлено.", purpose
        )
        return

    msg = MIMEText(body, "plain", "utf-8")
    msg["Subject"] = subject
    msg["From"] = settings.smtp_user
    msg["To"] = recipient

    try:
        await aiosmtplib.send(
            msg,
            hostname=settings.smtp_host,
            port=settings.smtp_port,
            username=settings.smtp_user,
            password=settings.smtp_password,
            use_tls=True,
        )
        logger.info("Письмо '%s' отправлено на %s", subject, recipient)
    except Exception:
        logger.exception("Ошибка при отправке письма на %s", recipient)
