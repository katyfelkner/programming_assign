"""
 Next, you will write a class to represent all cats. 
 In addition to the attributes from Pet, all cats share the same favorite toy: ``laser pointer''. 
 You are responsible for choosing an appropriate data type and location to store this information. 
 All cats can do the following actions: meow, play with the laser pointer, get age in cat years 
 (0 for 0-year-old cat, 15 for a one-year-old cat, 24 for a two-year-old cat, then 4 cat years for each human year of age after 2). 
 You are responsible for implementing functions for these behaviors. 
 You should override the play and speak functions from Pet. 
 Skeleton code is given below and in the provided Python files. 
"""

from solution.pet import Pet

class Cat(Pet):

    favorite_toy = "laser pointer"

    def __init__(self, name: str, age: int, weight: float):
        super().__init__(name, age, weight)
    
    def play(self):
        return f"{self.name} is trying to catch the {Cat.favorite_toy}!"
    
    def speak(self):
        return f"{self.name} says meow!"
        
    def get_cat_years(self):
        if self.age == 0:
            return 0
        elif self.age == 1:
            return 15
        else:
            return 24 + 4 * (self.age - 2)
