# GRADING INSTRUCTIONS
# To use this grading script, unzip the student's submission folder, 
# then run this script with the path to the student's code as a command line argument
# Usage:
# python test_OOP_hw.py ./path/to/student/code/dir
# in cases where students lose points, TAs are encouraged to look at student code and provide feedback on what they did wrong

# THIS GRADING SCRIPT IS BASED ON GRADING SCRIPTS FROM DSCI 510
# written by me, based on similar grading infrastructure from previous TAs

import importlib.util
import sys

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python test_OOP_hw.py ./path/to/student/code/dir")
        sys.exit(1)

    student_path = sys.argv[1]

    # Load student modules
    # load Pet class
    pet_spec = importlib.util.spec_from_file_location("pet", student_path)
    student_pet_class = importlib.util.module_from_spec(pet_spec)
    pet_spec.loader.exec_module(student_pet_class)

    # load Cat class
    cat_spec = importlib.util.spec_from_file_location("cat", student_path)
    student_cat_class = importlib.util.module_from_spec(cat_spec)
    cat_spec.loader.exec_module(student_cat_class)

    # load Dog class
    dog_spec = importlib.util.spec_from_file_location("dog", student_path)
    student_dog_class = importlib.util.module_from_spec(dog_spec)
    dog_spec.loader.exec_module(student_dog_class)

    # load Chihuahua class
    chi_spec = importlib.util.spec_from_file_location("chihuahua", student_path)
    student_chi_class = importlib.util.module_from_spec(chi_spec)
    chi_spec.loader.exec_module(student_chi_class)

    # load StBernard class
    sb_spec = importlib.util.spec_from_file_location("st_bernard", student_path)
    student_sb_class = importlib.util.module_from_spec(sb_spec)
    sb_spec.loader.exec_module(student_sb_class)

    total_score = 0

    print("Running tests for OOP Homework:")
    print("Testing Pet Class...")
    
    pet_score = 0

    # test constructor
    pet = student_pet_class.Pet("Spot", 4, 62.75)

    if pet.name == "Spot" and type(pet.name) == str:
        pet_score += 1
    if pet.age == 4 and type(pet.age) == int:
        pet_score += 1
    if pet.weight == 62.75 and type(pet.weight) == float:
        pet_score += 1
    if pet.favorite_foods == [] or pet.favorite_foods == set():
        pet_score += 2
    
    if pet_score != 5:
        print('problem with __init__ or internal data in class Pet')

    # play and speak methods
    play_correct = "Spot is playing!"
    speak_correct = "Spot says hello!"

    if pet.play() == play_correct:
        pet_score += 2

    else:
        print('problem with Pet.play')
        print(f"Expected: {play_correct}")
        print(f"Got: {pet.play()}")

    if pet.speak() == speak_correct:
        pet_score += 2

    else:
        print('problem with Pet.speak')
        print(f"Expected: {speak_correct}")
        print(f"Got: {pet.speak()}")

    # birthday and set weight methods
    pet.birthday()
    if pet.age == 5:
        pet_score += 2

    else:
        print('problem with Pet.birthday')
        print(f"Expected: 5")
        print(f"Got: {pet.age}")

    pet.set_weight(70.0)
    if pet.weight == 70.0:
        pet_score += 2

    else:
        print('problem with Pet.set_weight')
        print(f"Expected: 70.0")
        print(f"Got: {pet.weight}")

    # test favorite foods
    pet.add_favorite_food("kibble")
    if pet.favorite_foods == ['kibble'] or pet.favorite_foods == {'kibble'}:
        pet_score += 2

    else:
        print('problem with Pet.add_favorite_food')
        print("Expected: ['kibble'] or {'kibble'}")
        print(f"Got: {pet.favorite_foods}")

    # test eat method
    eaten = pet.eat()
    if eaten == 'kibble': # doesn't really test random selection - just very basic functionality
        pet_score += 3
    else:
        print('problem with Pet.eat')
        print("Expected: kibble")
        print(f"Got: {eaten}")

    pet2 = ("test pet", 0, 5)
    try:
        pet2.eat() # should raise ValueError
        print('problem with Pet.eat - ValueError not raised')
    except ValueError:
         pet_score += 2

    total_score += pet_score
    print(f"****** Pet class score: {pet_score}/20")

    print("Testing Cat Class...")

    cat_score = 0

    # test constructor
    cat = student_cat_class.Cat("Spot", 4, 8.5)

    if issubclass(student_cat_class, student_pet_class):
        cat_score += 2 # credit for correct import and parent class
    if isinstance(cat, student_cat_class) and isinstance(cat, student_pet_class):
        cat_score +=2 # credit for constructor with correct inheritance
    
    if cat_score != 4:
        print('problem with inheritance in Cat class')
    
    # class variable
    if student_cat_class.favorite_toy == "laser pointer":
        cat_score += 2
    else: 
        print("class variable in Cat not implemented correctly")

    # play and speak methods
    play_correct = "Spot is trying to catch the laser pointer!"
    speak_correct = "Spot says meow!"

    if cat.play() == play_correct:
        cat_score += 1

    else:
        print('problem with Cat.play')
        print(f"Expected: {play_correct}")
        print(f"Got: {cat.play()}")

    if cat.speak() == speak_correct:
        cat_score += 1

    else:
        print('problem with Cat.speak')
        print(f"Expected: {speak_correct}")
        print(f"Got: {cat.speak()}")

    # testing age in cat years
    cat2 = ("kitten", 0, 1)
    cat3 = ("young cat", 1, 4)
    
    if cat.get_cat_years() == 32:
        cat_score += 1
    if cat2.get_cat_years() == 15:
        cat_score += 0.5
    if cat3.get_cat_years() == 24:
        cat_score += 0.5
    
    total_score += cat_score
    print(f"****** Cat class score: {cat_score}/10")

    print("Testing Dog Class...")

    dog_score = 0

    # test constructor
    dog = student_dog_class.Dog("Fido", 4, 65, "ball")

    if issubclass(student_dog_class, student_pet_class):
        dog_score += 2 # credit for correct import and parent class
    if isinstance(dog, student_dog_class) and isinstance(dog, student_pet_class):
        dog_score +=2 # credit for constructor with correct inheritance
    if dog.favorite_toy == "ball":
        dog_score += 2
    
    if dog_score != 6:
        print('problem with inheritance or __init__ in Dog class')

    # play and speak methods
    play_correct = "Fido is fetching the ball!"
    speak_correct = "Fido says woof!"

    if dog.play() == play_correct:
        dog_score += 1

    else:
        print('problem with Dog.play')
        print(f"Expected: {play_correct}")
        print(f"Got: {dog.play()}")

    if dog.speak() == speak_correct:
        dog_score += 1

    else:
        print('problem with Dog.speak')
        print(f"Expected: {speak_correct}")
        print(f"Got: {dog.speak()}")

    # testing age in dog years  
    if dog.get_dog_years() == 28:
        dog_score += 2
    else:
        print('problem with Dog.get_dog_years')
        print(f"Expected: {dog.age * 7}")
        print(f"Got: {dog.get_dog_years()}")
    
    total_score += dog_score
    print(f"****** Dog class score: {dog_score}/10")

    print("Testing Chihuahua Class...")

    chi_score = 0

    # test constructor
    chi = student_chi_class.Chihuahua("Selena", 9, 6.6, "stuffed animal")

    if issubclass(student_chi_class, student_pet_class) and issubclass(student_chi_class, student_dog_class):
        chi_score += 1 # credit for correct import and parent class
    if isinstance(chi, student_chi_class) and isinstance(chi, student_dog_class) and isinstance(chi, student_pet_class):
        chi_score += 1 # credit for constructor with correct inheritance

    if chi_score != 2:
        print('problem with inheritance or __init__ in Chihuahua class')

    # check constructor weight validation
    try: 
        big_chi = student_chi_class.Chihuahua("Selena", 9, 1000, "stuffed animal")
        print("Chihuahua class allowed initializing a 1000 pound chihuahua")
    except ValueError:
        chi_score += 1.5

    try:
        chi.set_weight(1000)
        print("Chihuahua class allowed setting weight to 1000")
    except ValueError:
        chi_score += 1.5

    total_score += chi_score
    print(f"****** Chihuahua class score: {chi_score}/5")

    print("Testing St. Bernard Class...")

    sb_score = 0
    
    print(f"Total Score: {total_score}/50")

