import time

inventory = []  
spells = {
    "fireball": {"damage": 45, "mana_cost": 20},
    "shield": {"damage": 20, "defense": 10, "mana_cost": 10},
    "heal": {"damage": 10, "heal": 30, "mana_cost": 15}
}  

ingredients = {"mushroom", "herb", "crystal"}  
collected_ingredients = set()  

forest_coordinates = ((1, 2), (3, 4), (5, 6))
tower_coordinates = ((7, 8), (9, 10))

levels = {
    1: {
        "description": "Вы в магическом лесу. Здесь растут волшебные травы и грибы.",
        "task": "Соберите 3 ингредиента, ответив на логические вопросы.",
        "coordinates": forest_coordinates,
        "questions": {
            "mushroom": "Какое число будет следующим в последовательности: 2, 4, 8, 16, ...?",
            "herb": "Какое слово всегда пишется неправильно?",
            "crystal": "Какой месяц имеет 28 дней?"
        },
        "answers": {
            "mushroom": "32",
            "herb": "неправильно",
            "crystal": "все"
        }
    },
    2: {
        "description": "Вы в башне. Перед вами голем — каменный страж.",
        "task": "Победите голема, ответив на логические вопросы для использования заклинаний.",
        "coordinates": tower_coordinates,
        "questions": {
            "fireball": "Что тяжелее: килограмм пуха или килограмм железа?",
            "shield": "Если вчера был понедельник, то какой день будет послезавтра?",
            "heal": "Сколько будет 7 умножить на 8?"
        },
        "answers": {
            "fireball": "одинаково",
            "shield": "четверг",
            "heal": "56"
        }
    }
}

current_level = 1  
player_health = 100  
player_mana = 100  
golem_health = 150 
golem_damage = 35
player_defense = 0
max_player_defense = 20
damage_taken = 0
max_player_health = 100
max_player_mana = 100


def show_status():
    print("\n--- Состояние игрока ---")
    print(f"Здоровье: {player_health}")
    print(f"Мана: {player_mana}")
    print(f"Инвентарь: {inventory}")
    print(f"Собранные ингредиенты: {collected_ingredients}")
    print(f"Ваша защита:{player_defense}")

def show_spells():
    print("\n--- Доступные заклинания ---")
    for spell, details in spells.items():
        if spell == "fireball":
            print(f"{spell}: наносит {details['damage']} урона, стоимость маны = {details['mana_cost']}")
        elif spell == "shield":
            print(f"{spell}: наносит {details['damage']} урона и добавляет {details['defense']} защиты, стоимость маны = {details['mana_cost']}")
        elif spell == "heal":
            print(f"{spell}: наносит {details['damage']} урона и лечит на {details['heal']} здоровья, стоимость маны = {details['mana_cost']}")

def type_text(text, a=0.03):
    """Функция для последовательного вывода текста"""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(a)
    print()

def interact_level_1():
    global current_level
    print(f"\n--- Уровень {current_level} ---")
    type_text(levels[current_level]["description"])
    type_text(f"Задача: {levels[current_level]['task']}")
    show_status()

    while len(collected_ingredients) < 3:
        action = input("\nЧто вы хотите сделать? (собрать ингредиент/посмотреть инвентарь): ").lower()
        if action == "собрать ингредиент":
            ingredient = input("Какой ингредиент вы хотите собрать? (mushroom/herb/crystal): ").lower()
            if ingredient in ingredients and ingredient not in collected_ingredients:
                type_text(f"\nВопрос для сбора {ingredient}: {levels[current_level]['questions'][ingredient]}")
                answer = input("Ваш ответ: ").lower()
                if answer == levels[current_level]['answers'][ingredient]:
                    collected_ingredients.add(ingredient)
                    inventory.append(ingredient)
                    type_text(f"Правильно! Вы собрали {ingredient}!")
                else:
                    type_text("Неверно. Попробуйте ещё раз.")
            else:
                type_text("Такого ингредиента здесь нет или он уже собран.")
        elif action == "посмотреть инвентарь":
            show_status()
        else:
            type_text("Неверная команда.")

    type_text("\nВы собрали все ингредиенты! Переход в башню...")
    current_level = 2

def interact_level_2():
    global current_level, player_health, golem_health, player_mana, player_defense
    print(f"\n--- Уровень {current_level} ---")
    type_text(levels[current_level]["description"])
    type_text(f"Задача: {levels[current_level]['task']}")
    show_status()

    while golem_health > 0 and player_health > 0:
        print(f"\nЗдоровье голема: {golem_health}")
        action = input("\nЧто вы хотите сделать? (использовать заклинание/посмотреть инвентарь): ").lower()
        if action == "использовать заклинание":
            show_spells()
            spell = input("Какое заклинание вы хотите использовать? ").lower()
            if spell in spells:
                type_text(f"\nВопрос для использования {spell}: {levels[current_level]['questions'][spell]}")
                answer = input("Ваш ответ: ").lower()
                if answer == levels[current_level]['answers'][spell]:
                    if player_mana >= spells[spell]["mana_cost"]:
                        golem_health -= spells[spell]["damage"]
                        player_mana -= spells[spell]["mana_cost"]
                        type_text(f"Вы использовали {spell}! Голем потерял {spells[spell]['damage']} здоровья.")
                        if spell == "shield":
                            player_defense += spells[spell]["defense"]
                            if player_defense > max_player_defense:
                                player_defense = max_player_defense
                                type_text(f"Защита не может превышать 20")
                            else:
                                type_text(f"Ваша защита увеличена на {spells[spell]['defense']}")
                        elif spell == "heal":
                            player_health += spells[spell]["heal"]
                            if player_health>max_player_health:
                                player_health = max_player_health
                            type_text(f"Ваше здоровье увеличено на {spells[spell]['heal']}.")
                        if golem_health > 0:
                            damage_taken = golem_damage - player_defense
                            player_health -= damage_taken
                            type_text(f"Голем атакует! Вы получаете {damage_taken} урона.")
                        show_status()
                    else:
                        type_text("У вас недостаточно маны!")
                else:
                    type_text("Неверно.Голем атакует сильнее!")
                    damage_taken = golem_damage + 10 - player_defense
                    player_health -= damage_taken
                    type_text(f"Голем атакует! Вы получаете {damage_taken} урона.")
                    show_status()
        
            else:
                type_text("У вас нет такого заклинания.")
        elif action == "посмотреть инвентарь":
            show_status()
        else:
            type_text("Неверная команда.")

    if golem_health <= 0:
        type_text("\nВы победили голема! Переход в библиотеку...")
        current_level = 3
    else:
        type_text("\nВы проиграли. Игра окончена.")
        exit()

level_3_data = {
    3: {
        "description": "Вы в библиотеке. Здесь хранится древняя книга с рецептами древних заклинаний.",
        "task": "Расшифруйте слово чтобы восстановить здоровье или ману",
        "coordinates": ((11, 12),),
        "questions": {
            "восстановить здоровье": "яовкдрзо?",
            "восстановить ману": "итмяан?",
        },
        "answers": {
            "восстановить здоровье": "здоровяк",  
            "восстановить ману": "мантия",
        }
    },
    4: {
        "description": "Последний этап обучения. Каждый маг должен владеть зельеварением. Смешайте найденные ранее ингредиенты и сделайте свое первое зелье",
        "task": "Правильно расставьте слова чтобы получилась фраза",
        "questions": {
            "mushroomherb": "не, воробей, слово, поймаешь, вылетит, не",
            "herbmushroom": "не, воробей, слово, поймаешь, вылетит, не",
            "crystalmushroom": "делают, бояться, руки, глаза, а ,",
            "mushroomcrystal": "делают, бояться, руки, глаза, а ,",
            "crystalherb": "чем, лес, больше, в, дров, дальше, тем",
            "herbcrystal": "чем, лес, больше, дров, в, дальше, тем"
        },
        "answers": {
            "mushroomherb": "слово не воробей вылетит не поймаешь",
            "herbmushroom": "слово не воробей вылетит не поймаешь",
            "crystalmushroom": "глаза боятся а руки делают",
            "mushroomcrystal": "глаза боятся а руки делают",
            "crystalherb": "чем дальше в лес тем больше дров",  
            "herbcrystal": "чем дальше в лес тем больше дров"
        }
    }
}

levels.update(level_3_data)
buffs = {"восстановить здоровье", "восстановить ману"}

def interact_level_3():
    global current_level, player_health, player_mana, max_player_mana, max_player_health

    print(f"\n--- Уровень {current_level} ---")
    type_text(levels[current_level]["description"])
    type_text(f"Задача: {levels[current_level]['task']}")
    show_status()
    
    enhancement_used = False
    
    while not enhancement_used:
        action = input("\nЧто вы хотите сделать? (получить усиление/посмотреть инвентарь/продолжить): ").lower()
        if action == "получить усиление":
            buff = input("Выберите усиление (восстановить здоровье/восстановить ману): ").lower()
            if buff in buffs:
                type_text(f"\nВопрос для использования {buff}: {levels[current_level]['questions'][buff]}")
                answer = input("Ваш ответ: ").lower()
                if answer == levels[current_level]['answers'][buff]:
                    if buff == "восстановить здоровье":
                        player_health = 100
                        type_text("Здоровье восстановлено до максимума!")
                        enhancement_used = True
                    elif buff == "восстановить ману":
                        player_mana = 100
                        type_text("Мана восстановлена до максимума!")
                        enhancement_used = True
                else:
                    type_text("Неверный ответ! Попробуйте еще раз.")
            else:
                type_text("Нет такого усиления")
        elif action == "посмотреть инвентарь":
            show_status()
        elif action == "продолжить":
            break
        else:
            type_text("Неверное действие")
    
    current_level = 4
    type_text("Переход к созданию зелий...")

def interact_level_4():
    global player_health, player_mana, max_player_health, max_player_mana
    
    print(f"\n--- Уровень {current_level} ---")
    type_text(levels[current_level]["description"])
    type_text(f"Задача: {levels[current_level]['task']}")
    show_status()
    
    potion_created = False
    
    while not potion_created:
        action = input("Что вы хотите сделать? (скрафтить зелье/посмотреть инвентарь): ").lower()
        
        if action == "скрафтить зелье":
            type_text("Введите два ингредиента которые вы хотите смешать:")
            ingredient1 = input("Первый ингредиент: ").lower()
            ingredient2 = input("Второй ингредиент: ").lower()
            
            if ingredient1 in inventory and ingredient2 in inventory:
                combination1 = ingredient1 + ingredient2
                combination2 = ingredient2 + ingredient1
                
                if combination1 in levels[current_level]['questions']:
                    combination = combination1
                elif combination2 in levels[current_level]['questions']:
                    combination = combination2
                else:
                    type_text("Такая комбинация ингредиентов невозможна.")
                    continue
                
                type_text(f"\nВосстановите фразу: {levels[current_level]['questions'][combination]}")
                answer = input("Ваш ответ: ").lower()
                
                if answer == levels[current_level]['answers'][combination]:
                    if combination in ["mushroomherb", "herbmushroom"]:
                        max_player_mana = 200
                        player_mana = 200
                        type_text("Получилось зелье маны. Максимальный запас маны увеличен до 200")
                    elif combination in ["crystalmushroom", "mushroomcrystal"]:
                        player_health -= 20
                        type_text("Попробовав зелье вы чувствуете легкое недомогание. Вы сделали зелье отравления, ваше здоровье уменьшено на 20")
                    elif combination in ["crystalherb", "herbcrystal"]:
                        max_player_health = 150
                        player_health = 150
                        type_text("Вы скрафтили зелье здоровья, максимальный запас здоровья увеличивается до 150")
                    
                    inventory.remove(ingredient1)
                    inventory.remove(ingredient2)
                    potion_created = True
                    
                else:
                    type_text("Неверный ответ! Фраза собрана неправильно.")
            else:
                type_text("У вас нет этих ингредиентов в инвентаре.")
        elif action == "посмотреть инвентарь":
            show_status()
        else:
            type_text("Неверное действие")

# Основной цикл игры
def main():
    global current_level
    type_text("Добро пожаловать в школу магии! Ваша цель — пройти обучение и стать настоящим магом.")

    # Первый и второй уровни
    interact_level_1()
    interact_level_2()

    # Третий уровень
    interact_level_3()
    
    # Четвертый уровень 
    interact_level_4()
    
    type_text("\nПоздравляем! Вы прошли все уровни школы магии и готовы к дальнейшим испытаниям!")
    show_status()

if __name__ == "__main__":
    main()