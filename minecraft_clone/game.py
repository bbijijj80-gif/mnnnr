from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

# Инициализация приложения
app = Ursina()

# Цвета блоков
grass_color = color.rgb(0, 255, 0)
stone_color = color.rgb(128, 128, 128)
brick_color = color.rgb(255, 0, 0)
dirt_color = color.rgb(139, 69, 19)
wood_color = color.rgb(101, 67, 33)

# Текущий выбранный блок (по умолчанию трава)
block_choice = 1

class Voxel(Button):
    def __init__(self, position=(0,0,0), texture='white_cube', color=color.white):
        super().__init__(
            parent=scene,
            position=position,
            model='cube', # Стандартная модель куба в ursina
            origin_y=0.5,
            texture=texture,
            color=color,
            highlight_color=color.lime,
        )

    def input(self, key):
        if self.hovered:
            if key == 'left mouse down':
                destroy(self) # Разрушить блок
            
            if key == 'right mouse down':
                # Создать новый блок
                if block_choice == 1: c = grass_color
                elif block_choice == 2: c = stone_color
                elif block_choice == 3: c = brick_color
                elif block_choice == 4: c = dirt_color
                elif block_choice == 5: c = wood_color
                else: c = color.white
                
                Voxel(position=self.position + mouse.normal, color=c)

# Генерация пола (плоская земля)
for z in range(20):
    for x in range(20):
        voxel = Voxel(position=(x,0,z), color=grass_color)

# Игрок
player = FirstPersonController(speed=12)
player.cursor.visible = True
player.gravity = 0.5 # Низкая гравитация для ощущения полета

# Небо
Sky(color=color.cyan)

# Текст подсказки
text_info = Text(text='WASD - Ходить | ПРОБЕЛ - Летать/Прыгать | ЛКМ - Ломать | ПКМ - Строить\nЦифры 1-5: 1-Трава, 2-Камень, 3-Кирпич, 4-Земля, 5-Дерево', position=(-0.85, 0.45), scale=1, color=color.black)

def input(key):
    global block_choice
    if key == 'escape': quit()
    
    # Выбор блока
    if key == '1': block_choice = 1; player.color = grass_color
    if key == '2': block_choice = 2; player.color = stone_color
    if key == '3': block_choice = 3; player.color = brick_color
    if key == '4': block_choice = 4; player.color = dirt_color
    if key == '5': block_choice = 5; player.color = wood_color
    
    # Механика полета (творческий режим)
    if key == 'space':
        if player.y < 2: # Если на земле - прыжок
            player.velocity_y = 8
        else: # Если в воздухе - летим вверх
            player.velocity_y = 5

# Запуск игры
app.run()
