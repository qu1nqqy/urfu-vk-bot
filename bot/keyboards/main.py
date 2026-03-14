from vkbottle import Keyboard, KeyboardButtonColor, Text

# ---------------------------------------------------------------------------
# Главное меню
# ---------------------------------------------------------------------------
MAIN_MENU = (
    Keyboard(one_time=False, inline=False)
    .add(Text("Поселение"), color=KeyboardButtonColor.PRIMARY)
    .add(Text("Переселение"), color=KeyboardButtonColor.PRIMARY)
    .row()
    .add(Text("Оплата и задолженность"), color=KeyboardButtonColor.PRIMARY)
    .add(Text("Жалоба или предложение"), color=KeyboardButtonColor.PRIMARY)
    .row()
    .add(Text("Утеря документов / смена данных"), color=KeyboardButtonColor.PRIMARY)
    .add(Text("Связаться с сотрудником"), color=KeyboardButtonColor.PRIMARY)
    .row()
    .add(Text("Нет моей проблемы"), color=KeyboardButtonColor.NEGATIVE)
).get_json()

# ---------------------------------------------------------------------------
# Раздел «Поселение» — шаблоны заявлений
# ---------------------------------------------------------------------------
SETTLEMENT_MENU = (
    Keyboard(one_time=True, inline=False)
    .add(Text("Поселение впервые"), color=KeyboardButtonColor.SECONDARY)
    .row()
    .add(Text("Одноместное поселение"), color=KeyboardButtonColor.SECONDARY)
    .row()
    .add(Text("Шаблон: переселение"), color=KeyboardButtonColor.SECONDARY)
    .row()
    .add(Text("◀ Главное меню"), color=KeyboardButtonColor.NEGATIVE)
).get_json()

# ---------------------------------------------------------------------------
# Выбор общежития (для контактов и оплаты)
# ---------------------------------------------------------------------------
DORM_SELECT = (
    Keyboard(one_time=True, inline=False)
    .add(Text("Общежитие №1"), color=KeyboardButtonColor.SECONDARY)
    .add(Text("Общежитие №2"), color=KeyboardButtonColor.SECONDARY)
    .row()
    .add(Text("Общежитие №3"), color=KeyboardButtonColor.SECONDARY)
    .add(Text("Общежитие №4"), color=KeyboardButtonColor.SECONDARY)
    .row()
    .add(Text("Общежитие №5"), color=KeyboardButtonColor.SECONDARY)
    .add(Text("Общежитие №6"), color=KeyboardButtonColor.SECONDARY)
    .row()
    .add(Text("◀ Главное меню"), color=KeyboardButtonColor.NEGATIVE)
).get_json()

# ---------------------------------------------------------------------------
# Раздел «Утеря документов / смена данных»
# ---------------------------------------------------------------------------
DOCUMENTS_MENU = (
    Keyboard(one_time=True, inline=False)
    .add(Text("Утеря документов"), color=KeyboardButtonColor.SECONDARY)
    .add(Text("Сменил паспорт"), color=KeyboardButtonColor.SECONDARY)
    .row()
    .add(Text("Другая ситуация"), color=KeyboardButtonColor.SECONDARY)
    .row()
    .add(Text("◀ Главное меню"), color=KeyboardButtonColor.NEGATIVE)
).get_json()

# ---------------------------------------------------------------------------
# Подтверждение / отправка фото
# ---------------------------------------------------------------------------
PHOTO_CONFIRM = (
    Keyboard(one_time=True, inline=False)
    .add(Text("Отправить без фото"), color=KeyboardButtonColor.SECONDARY)
    .row()
    .add(Text("◀ Главное меню"), color=KeyboardButtonColor.NEGATIVE)
).get_json()

# ---------------------------------------------------------------------------
# Кнопка возврата в главное меню
# ---------------------------------------------------------------------------
BACK_TO_MENU = (
    Keyboard(one_time=True, inline=False)
    .add(Text("◀ Главное меню"), color=KeyboardButtonColor.NEGATIVE)
).get_json()
