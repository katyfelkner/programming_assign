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

# add an import statement here 

# add the correct parent class
class Cat(): # TODO ADD CORRECT PARENT CLASS

    # add any class variables here 

    def __init__(self, name: str, age: int, weight: float):
        # TODO implement constructor
        pass
    
    def play(self) -> str:
        # should return a string: "<Name> is trying to catch the <favorite toy>!"
        pass
    
    def speak(self) -> str:
        # should return a string: "<Name> is says meow!"
        pass
        
    def get_cat_years(self) -> int:
        # return age in cat years 
        # (0 for 0-year-old cat, 15 for a one-year-old cat, 
        # 24 for a two-year-old cat, then 4 cat years for each human year of age after 2).
        pass
