# ВК-бот ЖБК ИнЭУ УрФУ

Чат-бот ВКонтакте для жилищно-бытовой комиссии Института экономики и управления УрФУ.
Автоматизирует типовые обращения студентов по вопросам общежития.

## Стек

- Python 3.12 + [uv](https://docs.astral.sh/uv/)
- [vkbottle](https://github.com/vkbottle/vkbottle) 4.7 — асинхронная библиотека для ВК
- SQLAlchemy async + aiosqlite — база данных
- pydantic-settings — конфигурация
- aiosmtplib — отправка email-уведомлений

## Функционал (6 сценариев)

1. **Переселение** — инструкция + шаблон заявления (docx)
2. **Оплата и задолженность** — email ответственного сотрудника + уведомление
3. **Жалоба или предложение** — приём текста и фото, регистрация в БД
4. **Утеря документов / смена данных** — три ветки: пропуск, паспорт, другое
5. **Связаться с сотрудником** — контакты по номеру общежития
6. **Нет моей проблемы** — уведомление ответственному сотруднику на email

## Быстрый старт

### Локально

```bash
git clone <repo>
cd urfu

cp .env.example .env
# заполнить .env

# положить шаблон заявления
cp /path/to/zayavlenie.docx data/

uv sync
uv run python -m bot
```

### Docker (продакшн)

```bash
cp .env.example .env
# заполнить .env

docker build -t urfu-bot .
docker run -d \
  --name urfu-bot \
  --restart unless-stopped \
  --env-file .env \
  -v $(pwd)/data:/app/data \
  urfu-bot
```

## Конфигурация (.env)

| Переменная | Описание |
|---|---|
| `VK_TOKEN` | Токен группы ВКонтакте |
| `ADMIN_VK_ID` | VK ID первого администратора |
| `SMTP_HOST` | SMTP-сервер (напр. `smtp.yandex.ru`) |
| `SMTP_PORT` | Порт SMTP (465 для SSL) |
| `SMTP_USER` | Логин почты |
| `SMTP_PASSWORD` | Пароль / app-password |
| `DATABASE_URL` | Путь к SQLite (по умолчанию `sqlite+aiosqlite:///./data/bot.db`) |

## Команды администратора

Отправляются в личные сообщения группы от аккаунта с правами администратора.

| Команда | Описание |
|---|---|
| `/admin` | Справка по всем командам |
| `/stats` | Статистика обращений по категориям |
| `/emails` | Список email-адресов по назначениям |
| `/email_set <назначение> <email>` | Изменить email (напр. `/email_set payment fin@urfu.ru`) |
| `/admins` | Список администраторов |
| `/admin_add <vk_id>` | Назначить администратора |
| `/admin_remove <vk_id>` | Снять администратора |

### Назначения email

| Ключ | Когда отправляется |
|---|---|
| `payment` | Студент обратился по вопросу задолженности |
| `complaint` | Жалоба или предложение |
| `fallback` | Студент нажал «Нет моей проблемы» |
| `resettlement` | Запрос на переселение |

## Структура проекта

```
bot/
├── config.py          # pydantic-settings
├── state.py           # FSM-диспенсер
├── main.py            # точка входа, регистрация хендлеров
├── db/
│   ├── models.py      # SQLAlchemy: appeals, admins, email_configs
│   └── database.py    # сессия, хелперы
├── handlers/
│   ├── menu.py        # /start, приветствие
│   ├── resettlement.py
│   ├── payment.py
│   ├── complaint.py
│   ├── documents.py
│   ├── contacts.py
│   ├── fallback.py
│   └── admin.py       # панель администратора
├── keyboards/
│   └── main.py        # все клавиатуры
└── utils/
    └── email.py       # отправка уведомлений
data/
└── zayavlenie.docx    # шаблон заявления (предоставляет заказчик)
```
