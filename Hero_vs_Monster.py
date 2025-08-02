"""
Date : 2 Agustus 2025
Author : Bintang Fridel Putra
Project : OOP implementation, Hero VS Monster
"""

import os
system_os = os.name

match system_os:
    case "posix": os.system("clear")

class Character:
    def __init__(self, name, health, attack_power):

        self._name = name
        self._health = health
        self._attack_power = attack_power
        self._level = 1


    @property
    def name(self):
        return self._name
    
    @property
    def health(self):
        return self._health
    
    @property
    def attack_power(self):
        return self._attack_power
    
    @property
    def level(self):
        return self._level
    
    @health.setter
    def health(self, new_health):
        if not isinstance(new_health, (int,float)):
            raise TypeError("Health must be number, other than that forbiden")
        self._health = new_health

    @attack_power.setter
    def attack_power(self, new_attack_power):
        if not isinstance(new_attack_power, (int,float)):
            raise TypeError("Attack_power must be number, other than that forbiden")
        if new_attack_power < 0:
            raise ValueError("Attack power must more than 1")
        self._attack_power = new_attack_power

    def level_up(self):
        self._level += 1
        self._attack_power *= 110/100
        self._health *= 120/100

        print(f"{self.name} level up to {self.level}, attack power increase to {self.attack_power:,.0f}, and self health increase to {self.health:,.0f}")

# ------------------------------------------------------------------------------
class Hero: 
    def __init__(self, character, mana):
        self._mana = mana
        self._character = character

    @property
    def name(self):
        return self._character.name
    
    @property
    def health(self):
        return self._character.health
    
    @property
    def attack_power(self):
        return self._character.attack_power
    
    @property
    def mana(self):
        return self._mana
    
    @property
    def character(self):
        return self._character
        
    @health.setter
    def health(self, new_health):
        self._character.health = new_health
        
    @attack_power.setter
    def attack_power(self, new_attack_power):
        self._character.attack_power = new_attack_power

    def cast_spell(self, target, mana_cost, damage_multiplier):
        try:
            if self.mana < mana_cost:
                raise ValueError(f"Mana : {self.mana} doesn't enough\n")
            
            self._mana -= mana_cost
            total_attack = self.attack_power * damage_multiplier
            print(f"{self.name} throw spell with {total_attack:,.0f} amount of power to {target.name}")

            target.health -= total_attack
            if target.health < 0:
                target.health = 0
                print(f"Target Health after attack is {target.health}")
                print(f"---{target.name} is died---\n")
        except ValueError as e:
            print(e)

    def basic_attack(self, target):
        damage = self.attack_power
        target.health -= self.attack_power
        if target.health < 0:
            target.health = 0
        print(f"\n{self.name} attacked {target.name} with {damage:,.0f} damage !")

# ------------------------------------------------------------------------------
class Monster: 
    def __init__(self, character):
        self._character = character

    @property
    def name(self):
        return self._character.name
    
    @property
    def health(self):
        return self._character.health
        
    @property
    def attack_power(self):
        return self._character.attack_power

    @health.setter
    def health(self, new_health):
        self._character.health = new_health
        
    @attack_power.setter
    def attack_power(self, new_attack_power):
        self._character.attack_power = new_attack_power

    def special_attack(self,target):
        special_damage = self.attack_power * 1.5
        target.health -= special_damage
        print(f"{self.name} launch an attack to {target.name} with {special_damage} amount of power")
        if target.health < 0:
            target.health = 0

        print(f"Target Health after attack is {target.health}")

        if target.health > 0:
            print(f"{target.name} got attack with {special_damage} amount of damage, decrease the total health hero to {target.health}\n")
        else:
            print(f"---{target.name} got eliminated---\n")

# ------------------------------------------------------------------------------
class GameEntity:
    def __init__(self, character, logic_object):
        self._character = character
        self._logic_object = logic_object
    
    @property
    def name(self):
        return self._character.name # passthrough property
    
    @property
    def health(self):
        return self._character.health # passthrough property
        
    @property
    def attack_power(self):
        return self._character.attack_power # passthrough property
    
    @property
    def character(self):
        return self._character

    @property
    def logic_object(self):
        return self._logic_object
    
    @health.setter
    def health(self, new_health):
        self._character.health = new_health
        
    @attack_power.setter
    def attack_power(self, new_attack_power):
        self._character.attack_power = new_attack_power   

    def is_alive(self):
        return self.health > 0
    
# ------------------------------------------------------------------------------

class Game:
    def __init__(self, hero_entity, monster_entity):
        self._hero_entity = hero_entity
        self._monster_entity = monster_entity
        
    @property
    def name(self):
        return self._character.name
    
    @property
    def health(self):
        return self._character.health
        
    @property
    def attack_power(self):
        return self._character.attack_power
   
    @health.setter
    def health(self, new_health):
        self._character.health = new_health
        
    @attack_power.setter
    def attack_power(self, new_attack_power):
        self._character.attack_power = new_attack_power

    def start_game(self):
        print("OOP Project : Hero vs Monster\n".center(60))

        while self._hero_entity.is_alive() and self._monster_entity.is_alive():
            print(f"Player status : {self._hero_entity.name} , Health : {self._hero_entity.health:.0f}, Attack Power : {self._hero_entity.attack_power:.0f}")
            print(f"Enemy status : {self._monster_entity.name} , Health : {self._monster_entity.health:.0f}, Attack Power : {self._monster_entity.attack_power:.0f}\n")

            # Hero turn
            player_continues = self.get_user_input() 
            if not player_continues: 
                print("Game Ended. Thank you for playing.")
                break 

            # Check if the monster is still alive
            if not self._monster_entity.is_alive():
                print(f"--- {self._monster_entity.name} is died. You Win!!! ---")
                break

            # Monster turn
            if self._hero_entity.is_alive() and self._monster_entity.is_alive():
                print(f"\n{self._monster_entity.name} is attacking...")
                self._monster_entity.logic_object.special_attack(self._hero_entity)

                if not self._hero_entity.is_alive():
                    print(f"--- {self._hero_entity.name} is died. Game Over. ---")
                    break

        print("\nGame session is over.") # will apear when the loop is end

    print("\nGame session is over.")

    def get_user_input(self):
        while True:
            print("---Menu---")
            print("1. attack the enemy")
            print("2. use some spell")
            print("3. quit the game\n")
            input_user_str = input("choose 1 or 2 (1/2) : ")
            try:
                input_user = int(input_user_str)
                if input_user == 1:
                    self._hero_entity.logic_object.basic_attack(self._monster_entity)
                    return True 
                elif input_user == 2:
                    self._hero_entity.logic_object.cast_spell(self._monster_entity, mana_cost=30, damage_multiplier=2.0)
                    return True 
                elif input_user == 3:
                    return False 
                else:
                    print("Invalid Input. please choose 1,2, or 3.\n")
            except ValueError:
                print("Invalid Input. please choose 1,2,3.\n")

# --- CODE TO RUN THE GAME ---

# Build Character Object
char1 = Character("Zilong", 150, 25)
char2 = Character("Balmond", 200, 30)

# Make Hero and Monster object with Composition
hero_logic = Hero(char1, mana=100)
monster_logic = Monster(char2)

# Make GameEntity object
hero_entity = GameEntity(character=char1, logic_object=hero_logic)
monster_entity = GameEntity(character=char2, logic_object=monster_logic)

# Make game object and RUN IT !!!!
game = Game(hero_entity, monster_entity)
game.start_game()