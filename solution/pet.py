"""
Parent class Pet 
First, you will write the parent class Pet. All other classes will inherit
(directly or indirectly) from this class. All pets have the following attributes: name, age in years, weight
in pounds, and the names of zero or more favorite foods. Age should be an integer; you are responsible
for choosing appropriate data types for the other variables. 
Pets start with a name, age, and weight; favorite foods are added via a function call. 
All pets can do the following actions: play,
eat, speak, add a favorite food, have a birthday, set a new weight. You are responsible for implementing functions for these
behaviors. Skeleton code is given below and in the provided Python files.
"""

import random

class Pet:

    def __init__(self, name: str, age: int, weight: float):
        self.name = name
        self.age = age
        self.weight = weight
        self.favorite_foods = []
    
    def play(self):
        return f"{self.name} is playing!"
    
    def speak(self):
        return f"{self.name} says hello!"

    def add_favorite_food(self, food: str):
        self.favorite_foods.append(food)
    
    def eat(self):
        # if the pet has at least one favorite food, choose one at random and return the name of the food
        # if the pet has no favorite foods, raise a ValueError
        if self.favorite_foods:
            eaten = random.choice(self.favorite_foods)
            return eaten
        else:
            raise ValueError("no favorite foods to eat!")
        
    def birthday(self):
        self.age += 1
    
    def set_weight(self, new_weight: float):
        self.weight = new_weight