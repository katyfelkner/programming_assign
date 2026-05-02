"""
Next, you will write a classes to represent two specific breeds of dog: chihuahuas and St. Bernards. 
These dog breeds have limitations on weight. Chihuahuas can never weigh more than 15 pounds. 
A St. Bernard puppy (0 years old) can weigh 0-80 pounds. 
A one-year-old St. Bernard must weigh at least 80 pounds. 
At 2 years or older, St. Bernards must weigh at least 120 pounds. 
You are responsible for implementing weight checks for these dog breeds. 
You should override the constructor and weight-setting methods to implement these checks. 
Skeleton code is given below and in the provided Python files. """

from solution.dog import Dog
class Chihuahua(Dog):

    def __init__(self, name: str, age: int, weight: float, toy: str):
        if weight > 15.0:
            raise ValueError("Weight is too high for a chihuahua.")
        super().__init__(name, age, weight, toy)
        
    def set_weight(self, new_weight: float):
        if new_weight > 15.0:
            raise ValueError("Weight is too high for a chihuahua.")
        self.weight = new_weight