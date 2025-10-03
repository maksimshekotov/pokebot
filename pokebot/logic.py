from random import randint
import requests
import random
from datetime import datetime, timedelta

class Pokemon:
    pokemons = {}
    # Инициализация объекта (конструктор)
    def __init__(self, pokemon_trainer): 
        self.last_feed_time = datetime.now()
        self.pokemon_trainer = pokemon_trainer   
        self.pokemon_number = randint(1,1000)
        self.img = self.get_img()
        self.name = self.get_name()
        self.hp = random.randint(50,100)
        self.dmg = random.randint(9,20)
        Pokemon.pokemons[pokemon_trainer] = self

    
    # Метод для получения имени покемона через API
    def get_img(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)
        if response.status_code == 200:
            img = response.json()
            return img['sprites']['other']['official-artwork']['front_default']
        else:
            return "there was an error in the code"

    def get_name(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return (data['forms'][0]['name'])
        else:
            return "there was an error in the code"


    # Метод класса для получения информации
    def info(self):
        b = f"Имя: {self.name}, урон {self.dmg}, хп {self.hp}"
        return b
    def show_img(self):
        return self.img

    def attack(self, enemy):
            if isinstance(enemy, Mage):
                chance = randint(1,5)
                if chance == 1:
                    return "Покемон-волшебник применил щит в сражении"
            if enemy.hp > self.dmg:
                enemy.hp -= self.dmg
                return f"""Сражение @{self.pokemon_trainer} с @{enemy.pokemon_trainer}
            здоровье @{enemy.pokemon_trainer} теперь {enemy.hp}"""
            else:
                enemy.hp = 0
                return f"Победа @{self.pokemon_trainer} над @{enemy.pokemon_trainer}! "
            

    # def feed(self, feed_interval = 20, hp_increase = 15 ): 
    #     tm = timedelta(seconds=feed_interval)  
    #     self.current_time = datetime.now()
    #     allow = (self.last_feed_time() + tm)
    #     if self.current_time > allow:
    #         self.hp += hp_increase
    #         self.last_feed_time = self.current_time
    #         self.last_feed_time = datetime.now()
    #         return f"Здоровье покемона увеличено. Текущее здоровье: {self.hp}"
    #     else:
    #         print(self.last_feed_time)
    #         res = (allow - self.last_feed_time())
    #         print(res)
    #         return f"Следующее время кормления покемона: {allow}, подожтите {res} секунд"
        
    def feed(self, feed_interval = 20, hp_increase = 10 ):
        current_time = datetime.now() #1 ошибка: datetime.current()  
        delta_time = timedelta(seconds=feed_interval) #2 ошибка:timedelete  и 3 ошибка: hours=feed_interval
        print(current_time)
        print(self.last_feed_time)
        if (current_time - self.last_feed_time) > delta_time:  
            self.hp += hp_increase
            self.last_feed_time = current_time
            return f"Здоровье покемона увеличено. Текущее здоровье: {self.hp}"
        else:
            return f"Следующее время кормления покемона: {self.last_feed_time+delta_time}"
class Mage(Pokemon):
    def attack(self, enemy):
        pass
    def feed(self, feed_interal = 20, hp_increase = 25):
        super().feed()

class Warrior(Pokemon):
    def attack(self, enemy):
        n = randint(1,3)
        if n == 1:
            extradmg = randint(1, 9)
            self.dmg += extradmg
            result = super().attack(enemy)
            self.dmg -= extradmg 
            return result + f"\nБоец применил супер-атаку силой:{extradmg} "
        else:
            result = super().attack(enemy)
            return result
    def feed(self, feed_interal = 10, hp_increase = 15):
        super().feed()
if __name__ == '__main__':
    mage = Mage("username1")
    warrior = Warrior("username2")
    print(mage.info())
    print()
    print(warrior.info())
    print()
    print(warrior.attack(mage))
