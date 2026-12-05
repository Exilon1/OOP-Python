# 1.1. Недавняя игра Control:Resonant.
#
# Классы:
#
# Локация. Имеется флаг, доступна ли карта для просмотра. Процент заражения территории вражескими NPC. Флаг доступности быстрого перемещения. Список активных квестов на карте. Флаг, убит ли босс на локации.
#
# Босс. Число этапов для полной победы над ним. Типы урона. Список наград для игрока.
#
# Навык в цепочке навыков. Описание навыка. Стоимость открытия. Флаг, открыт ли игроком. Следующий навык.

# 1.2.
class Processor:
  manufacturer: str = ""
  model: str = ""
  cores: int = 0
  threads: int = 0
  frequency: float = 0.0
  socket: str = ""

class GraphicsCard:
  manufacturer: str = ""
  model: str = ""
  memory_size: int = 0
  memory_type: str = ""
  frequency: float = 0.0
  power_consumption: int = 0

class Computer:
  name: str = ""
  processor: Processor | None = None
  graphics_card: GraphicsCard | None = None
  ram_size: int = 0
  storage_size: int = 0
  power_supply: int = 0
  operating_system: str = ""

# 1.3.
def overclock(processor: Processor):
  processor.frequency += 0.5

cpu = Processor()
cpu.frequency = 4.0

print(cpu.frequency)  # 4.0

overclock(cpu)

print(cpu.frequency)  # 4.5