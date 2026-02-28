from vkbottle import BuiltinStateDispenser

# Общий диспенсер состояний — используется в Bot и во всех хендлерах
dispenser = BuiltinStateDispenser()

# Временное хранилище данных между шагами FSM (очищается при удалении состояния)
user_data: dict[int, dict] = {}
