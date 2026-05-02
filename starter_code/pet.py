"""
Starter Code for Parent class Pet 
First, you will write the parent class Pet. All other classes will inherit
(directly or indirectly) from this class. All pets have the following attributes: name, age in years, weight
in pounds, and the names of zero or more favorite foods. Age should be an integer; you are responsible
for choosing appropriate data types for the other variables. 
Pets start with a name, age, and weight; favorite foods are added via a function call. 
All pets can do the following actions: play,
eat, speak, add a favorite food, have a birthday, set a new weight. You are responsible for implementing functions for these
behaviors. Skeleton code is given below and in the provided Python files.
"""

# you may want to import from standard library 

class Pet:

    def __init__(self, name: str, age: int, weight: float):
        # TODO implement constructor
        pass
    
    def play(self) -> str:
        # should return a string: "<Name> is playing!"
        pass
    
    def speak(self) -> str:
        # should return a string: "<Name> is says hello!"
        pass

    def add_favorite_food(self, food: str):
        # add a food to the pet's favorite foods. no return value (void)
        pass
    
    def eat(self) -> str:
        # if the pet has at least one favorite food, choose one at random and return the name of the food
        # if the pet has no favorite foods, raise a ValueError
        pass
        
    def birthday(self):
        # increment pet's age. no return value (void)
        pass
    
    def set_weight(self, new_weight: float):
        # set pet's weight to. no return value (void)
        pass