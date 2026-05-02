"""
Next, you will write a class to represent all dogs. 
In addition to the attributes from Pet, all dogs have a favorite toy. 
You are responsible for choosing an appropriate data type to store this information. 
All dogs can do the following actions: bark, play fetch, get age in dog years (7 * age in human years). 
You are responsible for implementing functions for these behaviors. 
You should override the play and speak functions from Pet. 
Starter code is given below and in the provided Python files. 
"""
    
# add an import statement here 

# add the correct parent class
class Dog(): # TODO ADD CORRECT PARENT CLASS

    def __init__(self, name: str, age: int, weight: float):
        # TODO implement constructor
        pass
    
    def play(self) -> str:
        # should return a string: "<Name> is fetching the <favorite toy>!"
        pass
    
    def speak(self) -> str:
        # should return a string: "<Name> is says woof!"
        pass
        
    def get_dog_years(self) -> int:
        # return age in dog years
        # 1 human year = 7 dog years
        pass