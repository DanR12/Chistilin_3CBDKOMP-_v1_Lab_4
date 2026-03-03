import random
import math

class Character:
    """Базовий клас для всіх учасників бою."""
    def __init__(self, name, hp, max_attack, max_defense):
        self.name = name
        self.hp = hp
        self.max_attack = max_attack
        self.max_defense = max_defense

    def is_alive(self):
        return self.hp > 0

    def roll_attack(self):
        """Генерує випадкову силу атаки від 1 до максимальної."""
        return random.randint(1, self.max_attack)

    def roll_defense(self):
        """Генерує випадковий рівень захисту від 1 до максимального."""
        return random.randint(1, self.max_defense)

    def take_damage(self, amount):
        """Зменшує здоров'я на задану величину."""
        self.hp -= amount
        # Здоров'я не може бути менше 0 для зручності відображення
        if self.hp < 0:
            self.hp = 0

class Hero(Character):
    """Клас Героя, що наслідується від Character."""
    def __init__(self, name, hero_type):
        if hero_type == '1': # Воїн з мечем (гарний захист)
            super().__init__(name, hp=100, max_attack=20, max_defense=30)
            self.hero_class = "Воїн з мечем"
        elif hero_type == '2': # Лучник (ефективне ураження)
            super().__init__(name, hp=80, max_attack=35, max_defense=15)
            self.hero_class = "Лучник"
        else:
            # За замовчуванням
            super().__init__(name, hp=90, max_attack=25, max_defense=20)
            self.hero_class = "Мандрівник"

    def choose_action(self):
        """Вибір дії героєм через консоль."""
        print(f"\n{self.name}, твій хід! (Здоров'я: {self.hp})")
        print("1 - Атакувати")
        print("2 - Захищатися")
        choice = input("Обери дію (1 або 2): ")
        return 'attack' if choice == '1' else 'defend'

class Dragon(Character):
    """Клас Дракона, що наслідується від Character."""
    def __init__(self):
        dragon_names = ["Смауг", "Алдуїн", "Балеріон", "Шіванах"]
        dragon_types = [
            ("Вогняний", 120, 30, 10), # Дихає вогнем (сильна атака, слабкий захист)
            ("Броньований", 150, 20, 25) # Б'є лапою (слабша атака, багато ХП і захисту)
        ]
        
        name = random.choice(dragon_names)
        d_type, hp, atk, dfn = random.choice(dragon_types)
        
        full_name = f"Дракон {name} ({d_type})"
        super().__init__(full_name, hp, atk, dfn)

    def choose_action(self):
        """Випадковий вибір дії для дракона."""
        return random.choice(['attack', 'defend'])

def battle():
    print("=== БИТВА З ДРАКОНОМ ===")
    hero_name = input("Введіть ім'я вашого героя: ")
    print("Оберіть клас героя:")
    print("1 - Воїн з мечем (Гарний захист)")
    print("2 - Лучник (Ефективне ураження)")
    hero_type = input("Ваш вибір (1 або 2): ")
    
    hero = Hero(hero_name, hero_type)
    dragon = Dragon()
    
    print(f"\nВаш герой {hero.name} ({hero.hero_class}) виходить на арену!")
    print(f"Зустрічайте супротивника: {dragon.name}!")
    print(f"Початкові стани -> {hero.name}: {hero.hp} HP | {dragon.name}: {dragon.hp} HP")
    
    round_num = 1
    
    # Головний цикл бою
    while hero.is_alive() and dragon.is_alive():
        print(f"\n--- РАУНД {round_num} ---")
        
        # Отримуємо вибір дій
        hero_action = hero.choose_action()
        dragon_action = dragon.choose_action()
        
        print(f"\nДракон вирішив: {'Атакувати' if dragon_action == 'attack' else 'Захищатися'}.")
        
        # Обробка ситуацій
        if hero_action == 'attack' and dragon_action == 'attack':
            # Співпадіння атак
            h_atk = hero.roll_attack()
            d_atk = dragon.roll_attack()
            print(f"Зіткнення атак! Герой б'є з силою {h_atk}, Дракон б'є з силою {d_atk}.")
            
            if h_atk == d_atk:
                dmg = math.ceil(h_atk / 2)
                print(f"Сили рівні! Обидва отримують по {dmg} шкоди.")
                hero.take_damage(dmg)
                dragon.take_damage(dmg)
            elif h_atk > d_atk:
                print(f"Атака Героя сильніша! Дракон отримує {h_atk} шкоди.")
                dragon.take_damage(h_atk)
            else:
                print(f"Атака Дракона сильніша! Герой отримує {d_atk} шкоди.")
                hero.take_damage(d_atk)
                
        elif hero_action == 'attack' and dragon_action == 'defend':
            # Герой атакує, дракон захищається
            h_atk = hero.roll_attack()
            d_def = dragon.roll_defense()
            print(f"Герой атакує з силою {h_atk}, Дракон захищається з рівнем {d_def}.")
            
            if h_atk > d_def:
                dmg = h_atk - d_def
                print(f"Захист пробито! Дракон отримує {dmg} шкоди.")
                dragon.take_damage(dmg)
            else:
                print("Атаку повністю відбито захистом Дракона! Шкоди немає.")
                
        elif hero_action == 'defend' and dragon_action == 'attack':
            # Дракон атакує, герой захищається
            h_def = hero.roll_defense()
            d_atk = dragon.roll_attack()
            print(f"Дракон атакує з силою {d_atk}, Герой захищається з рівнем {h_def}.")
            
            if d_atk > h_def:
                dmg = d_atk - h_def
                print(f"Захист пробито! Герой отримує {dmg} шкоди.")
                hero.take_damage(dmg)
            else:
                print("Атаку повністю відбито захистом Героя! Шкоди немає.")
                
        elif hero_action == 'defend' and dragon_action == 'defend':
            # Обидва захищаються
            print("Герой та дракон виставили захист одночасно. Нічия, ніхто не отримує шкоди.")
            
        print(f"> Статус після раунду: {hero.name} ({hero.hp} HP) | {dragon.name} ({dragon.hp} HP)")
        round_num += 1

    # Визначення переможця
    print("\n=== БІЙ ЗАВЕРШЕНО ===")
    if hero.is_alive() and not dragon.is_alive():
        print(f"ПЕРЕМОГА! {hero.name} здолав дракона {dragon.name}!")
    elif dragon.is_alive() and not hero.is_alive():
        print(f"ПОРАЗКА... Дракон {dragon.name} виявився сильнішим.")
    else:
        print("ВЗАЄМНЕ ЗНИЩЕННЯ! Обидва учасники впали в бою.")

if __name__ == "__main__":
    battle()