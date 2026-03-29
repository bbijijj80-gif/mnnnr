#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Симулятор Родителей
Текстовая игра про воспитание ребенка
"""

import random
import time
from datetime import datetime

class Child:
    def __init__(self, name):
        self.name = name
        self.age = 0  # лет
        self.happiness = 100  # 0-100
        self.health = 100  # 0-100
        self.education = 0  # 0-100
        self.hunger = 50  # 0-100 (0 = сыт, 100 = голоден)
        
    def grow_up(self):
        """Ребенок растет"""
        if self.age < 18:
            self.age += 1
            
    def update_status(self):
        """Обновление состояния ребенка"""
        self.hunger = min(100, self.hunger + random.randint(5, 15))
        if self.hunger > 70:
            self.happiness -= random.randint(5, 10)
            self.health -= random.randint(2, 5)
            
    def __str__(self):
        return f"{self.name}, {self.age} лет"


class Parent:
    def __init__(self, name):
        self.name = name
        self.energy = 100  # 0-100
        self.money = 1000  # стартовый капитал
        self.stress = 0  # 0-100
        
    def rest(self):
        """Отдых"""
        self.energy = min(100, self.energy + 30)
        self.stress = max(0, self.stress - 10)
        
    def work(self):
        """Работа"""
        if self.energy >= 20:
            earnings = random.randint(80, 150)
            self.money += earnings
            self.energy -= 20
            self.stress = min(100, self.stress + 15)
            return earnings
        return 0


class ParentingSimulator:
    def __init__(self):
        print("=" * 50)
        print("🏠 СИМУЛЯТОР РОДИТЕЛЕЙ 🏠")
        print("=" * 50)
        
        # Создание родителей
        parent1_name = input("Введите имя первого родителя: ")
        parent2_name = input("Введите имя второго родителя: ")
        
        self.parent1 = Parent(parent1_name)
        self.parent2 = Parent(parent2_name)
        
        # Создание ребенка
        child_name = input("Введите имя ребенка: ")
        self.child = Child(child_name)
        
        self.year = 0
        self.game_over = False
        
    def display_status(self):
        """Отображение текущего статуса"""
        print("\n" + "=" * 50)
        print(f"📅 Год: {self.year} | Возраст ребенка: {self.child.age} лет")
        print("=" * 50)
        
        print(f"\n👶 {self.child}")
        print(f"   Счастье: {'❤️' * (self.child.happiness // 10)}{'💔' * (10 - self.child.happiness // 10)} {self.child.happiness}%")
        print(f"   Здоровье: {'💪' * (self.child.health // 10)}{'🏥' * (10 - self.child.health // 10)} {self.child.health}%")
        print(f"   Образование: {'📚' * (self.child.education // 10)}{'📖' * (10 - self.child.education // 10)} {self.child.education}%")
        print(f"   Голод: {'🍗' * (10 - self.child.hunger // 10)}{'😋' * (self.child.hunger // 10)} {self.child.hunger}%")
        
        print(f"\n👨‍👩‍👧‍👦 {self.parent1.name}:")
        print(f"   Энергия: {'⚡' * (self.parent1.energy // 10)}{'😴' * (10 - self.parent1.energy // 10)} {self.parent1.energy}%")
        print(f"   Деньги: 💰 {self.parent1.money}$")
        print(f"   Стресс: {'😌' * (10 - self.parent1.stress // 10)}{'🤯' * (self.parent1.stress // 10)} {self.parent1.stress}%")
        
        print(f"\n👨‍👩‍👧‍👦 {self.parent2.name}:")
        print(f"   Энергия: {'⚡' * (self.parent2.energy // 10)}{'😴' * (10 - self.parent2.energy // 10)} {self.parent2.energy}%")
        print(f"   Деньги: 💰 {self.parent2.money}$")
        print(f"   Стресс: {'😌' * (10 - self.parent2.stress // 10)}{'🤯' * (self.parent2.stress // 10)} {self.parent2.stress}%")
        
        total_money = self.parent1.money + self.parent2.money
        print(f"\n💵 Общий бюджет семьи: {total_money}$")
        print("=" * 50)
        
    def show_actions(self):
        """Показ доступных действий"""
        print("\n🎮 ДОСТУПНЫЕ ДЕЙСТВИЯ:")
        print("1. 🍼 Покормить ребенка (-50$, -10 энергии)")
        print("2. 🎮 Поиграть с ребенком (-20 энергии, +счастье)")
        print("3. 📚 Позаниматься образованием (-100$, -15 энергии, +образование)")
        print("4. 🏥 Отвести к врачу (-200$, +здоровье)")
        print("5. 💼 Первому родителю пойти на работу")
        print("6. 💼 Второму родителю пойти на работу")
        print("7. 😴 Отдохнуть первому родителю")
        print("8. 😴 Отдохнуть второму родителю")
        print("9. 🛒 Купить игрушки (-150$, ++счастье)")
        print("10. 🍰 Купить торт (-80$, +счастье, -голод)")
        print("11. ⏭️ Пропустить год")
        print("0. 🚪 Выход из игры")
        
    def perform_action(self, choice):
        """Выполнение выбранного действия"""
        if choice == "1":  # Покормить
            cost = 50
            total_money = self.parent1.money + self.parent2.money
            if total_money >= cost:
                if self.parent1.energy >= 10 or self.parent2.energy >= 10:
                    if self.parent1.money >= cost:
                        self.parent1.money -= cost
                        payer = self.parent1
                    else:
                        self.parent2.money -= cost
                        payer = self.parent2
                    
                    if payer.energy >= 10:
                        payer.energy -= 10
                    else:
                        (self.parent1 if payer == self.parent2 else self.parent2).energy -= 10
                    
                    self.child.hunger = max(0, self.child.hunger - 40)
                    self.child.happiness = min(100, self.child.happiness + 10)
                    print(f"✅ Вы покормили {self.child.name}! Голод уменьшился.")
                else:
                    print("❌ Недостаточно энергии у обоих родителей!")
            else:
                print("❌ Недостаточно денег!")
                
        elif choice == "2":  # Поиграть
            if self.parent1.energy >= 20 or self.parent2.energy >= 20:
                if self.parent1.energy >= 20:
                    self.parent1.energy -= 20
                else:
                    self.parent2.energy -= 20
                
                self.child.happiness = min(100, self.child.happiness + 20)
                self.child.hunger = min(100, self.child.hunger + 10)
                print(f"✅ Вы поиграли с {self.child.name}! Счастье выросло!")
            else:
                print("❌ Недостаточно энергии у обоих родителей!")
                
        elif choice == "3":  # Образование
            cost = 100
            total_money = self.parent1.money + self.parent2.money
            if total_money >= cost:
                if self.parent1.energy >= 15 or self.parent2.energy >= 15:
                    if self.parent1.money >= cost:
                        self.parent1.money -= cost
                    else:
                        self.parent2.money -= cost
                    
                    if self.parent1.energy >= 15:
                        self.parent1.energy -= 15
                    else:
                        self.parent2.energy -= 15
                    
                    self.child.education = min(100, self.child.education + 15)
                    print(f"✅ {self.child.name} получил новые знания!")
                else:
                    print("❌ Недостаточно энергии у обоих родителей!")
            else:
                print("❌ Недостаточно денег!")
                
        elif choice == "4":  # Врач
            cost = 200
            total_money = self.parent1.money + self.parent2.money
            if total_money >= cost:
                if self.parent1.money >= cost:
                    self.parent1.money -= cost
                else:
                    self.parent2.money -= cost
                
                self.child.health = min(100, self.child.health + 30)
                self.child.hunger = min(100, self.child.hunger + 5)
                print(f"✅ {self.child.name} прошел медицинский осмотр!")
            else:
                print("❌ Недостаточно денег!")
                
        elif choice == "5":  # Работа родителя 1
            earnings = self.parent1.work()
            if earnings > 0:
                print(f"✅ {self.parent1.name} заработал {earnings}$")
            else:
                print(f"❌ {self.parent1.name} слишком устал для работы!")
                
        elif choice == "6":  # Работа родителя 2
            earnings = self.parent2.work()
            if earnings > 0:
                print(f"✅ {self.parent2.name} заработал {earnings}$")
            else:
                print(f"❌ {self.parent2.name} слишком устал для работы!")
                
        elif choice == "7":  # Отдых родителя 1
            self.parent1.rest()
            print(f"✅ {self.parent1.name} отдохнул и набрался сил!")
            
        elif choice == "8":  # Отдых родителя 2
            self.parent2.rest()
            print(f"✅ {self.parent2.name} отдохнул и набрался сил!")
            
        elif choice == "9":  # Игрушки
            cost = 150
            total_money = self.parent1.money + self.parent2.money
            if total_money >= cost:
                if self.parent1.money >= cost:
                    self.parent1.money -= cost
                else:
                    self.parent2.money -= cost
                
                self.child.happiness = min(100, self.child.happiness + 30)
                print(f"✅ Вы купили игрушки! {self.child.name} в восторге!")
            else:
                print("❌ Недостаточно денег!")
                
        elif choice == "10":  # Торт
            cost = 80
            total_money = self.parent1.money + self.parent2.money
            if total_money >= cost:
                if self.parent1.money >= cost:
                    self.parent1.money -= cost
                else:
                    self.parent2.money -= cost
                
                self.child.happiness = min(100, self.child.happiness + 15)
                self.child.hunger = max(0, self.child.hunger - 25)
                print(f"✅ Вы купили торт! {self.child.name} доволен!")
            else:
                print("❌ Недостаточно денег!")
                
        elif choice == "11":  # Пропустить год
            self.next_year()
            
        elif choice == "0":  # Выход
            self.game_over = True
            print("\n👋 Спасибо за игру!")
            
        else:
            print("❌ Неверный выбор!")
            
    def next_year(self):
        """Переход к следующему году"""
        print("\n⏳ Прошел год...")
        time.sleep(1)
        
        self.year += 1
        self.child.grow_up()
        self.child.update_status()
        
        # Случайные события
        events = [
            ("🎉 День рождения!", lambda: setattr(self.child, 'happiness', min(100, self.child.happiness + 20))),
            ("🤧 Ребенок заболел", lambda: setattr(self.child, 'health', max(0, self.child.health - 15))),
            ("🏆 Ребенок получил награду в школе", lambda: setattr(self.child, 'education', min(100, self.child.education + 10))),
            ("💸 Неожиданные расходы", lambda: self.random_expenses()),
            ("🎁 Подарок от бабушки", lambda: self.grandma_gift()),
        ]
        
        if random.random() < 0.6:  # 60% шанс события
            event = random.choice(events)
            print(f"\n{event[0]}")
            event[1]()
            
        # Проверка условий поражения
        self.check_game_over()
        
    def random_expenses(self):
        """Случайные расходы"""
        expenses = random.randint(100, 300)
        total_money = self.parent1.money + self.parent2.money
        if total_money >= expenses:
            if self.parent1.money >= expenses:
                self.parent1.money -= expenses
            else:
                self.parent2.money -= expenses
            print(f"   Пришлось потратить {expenses}$ на непредвиденные расходы")
        else:
            self.parent1.money = 0
            self.parent2.money = 0
            print(f"   Пришлось потратить все деньги на расходы!")
            
    def grandma_gift(self):
        """Подарок от бабушки"""
        gift = random.randint(200, 500)
        if random.choice([True, False]):
            self.parent1.money += gift
            print(f"   Бабушка подарила {gift}$ {self.parent1.name}!")
        else:
            self.parent2.money += gift
            print(f"   Бабушка подарила {gift}$ {self.parent2.name}!")
            
    def check_game_over(self):
        """Проверка условий окончания игры"""
        total_money = self.parent1.money + self.parent2.money
        
        if self.child.health <= 0:
            print("\n❌ GAME OVER")
            print("Здоровье ребенка упало до нуля!")
            self.game_over = True
            
        elif self.child.happiness <= 0:
            print("\n❌ GAME OVER")
            print("Ребенок стал глубоко несчастен!")
            self.game_over = True
            
        elif total_money < -500:
            print("\n❌ GAME OVER")
            print("Семья обанкротилась!")
            self.game_over = True
            
        elif self.child.age >= 18:
            print("\n🎉 ПОБЕДА!")
            print(f"Вы успешно вырастили {self.child.name} до совершеннолетия!")
            print(f"\n📊 ИТОГИ:")
            print(f"   Счастье: {self.child.happiness}%")
            print(f"   Здоровье: {self.child.health}%")
            print(f"   Образование: {self.child.education}%")
            
            score = self.child.happiness + self.child.health + self.child.education
            if score >= 250:
                print("   Оценка: ОТЛИЧНО! 🌟🌟🌟")
            elif score >= 200:
                print("   Оценка: ХОРОШО! 🌟🌟")
            elif score >= 150:
                print("   Оценка: УДОВЛЕТВОРИТЕЛЬНО! 🌟")
            else:
                print("   Оценка: ПЛОХО! 😞")
                
            self.game_over = True
            
    def run(self):
        """Основной игровой цикл"""
        while not self.game_over:
            self.display_status()
            self.show_actions()
            
            choice = input("\nВыберите действие (0-11): ")
            self.perform_action(choice)
            
            if choice != "11" and choice != "0":  # Если не пропуск года и не выход
                # Небольшое обновление состояния каждый ход
                self.child.hunger = min(100, self.child.hunger + 2)
                
                if self.parent1.stress > 80 or self.parent2.stress > 80:
                    print("\n⚠️ Внимание! Высокий уровень стресса у родителей!")
                    
                if self.child.hunger > 80:
                    print(f"\n⚠️ {self.child.name} очень голоден!")


if __name__ == "__main__":
    try:
        game = ParentingSimulator()
        game.run()
    except KeyboardInterrupt:
        print("\n\n👋 Игра прервана. До свидания!")
    except Exception as e:
        print(f"\n❌ Произошла ошибка: {e}")
