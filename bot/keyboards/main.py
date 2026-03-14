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
    .row()
    .add(Text("Связаться с сотрудником"), color=KeyboardButtonColor.NEGATIVE)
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

