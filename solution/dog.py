"""
Next, you will write a class to represent all dogs. 
In addition to the attributes from Pet, all dogs have a favorite toy. 
You are responsible for choosing an appropriate data type to store this information. 
All dogs can do the following actions: bark, play fetch, get age in dog years (7 * age in human years). 
You are responsible for implementing functions for these behaviors. 
You should override the play and speak functions from Pet. 
Starter code is given below and in the provided Python files. 
"""

from solution.pet import Pet

class Dog(Pet):

    def __init__(self, name: str, age: int, weight: float, toy: str):
        super().__init__(name, age, weight)
        self.favorite_toy = toy
    
    def play(self):
        return f"{self.name} is fetching the {self.favorite_toy}!"
    
    def speak(self):
        return f"{self.name} says woof!"
        
    def get_dog_years(self):
        return 7 * self.age 