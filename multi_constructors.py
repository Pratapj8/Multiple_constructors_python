# We can use the multiple constructors in python using *args and **kwargs but it is not a good practice
# because it makes the code less readable and maintainable.

# Args == postional arguments
# Kwargs == keyword arguments

class Animal:
    def __init__(self, *args):
        if len(args) == 1:
            self.name = args[0]
        elif len(args) == 2:
            self.name = args[0]
            self.species = args[1]
        elif len(args) == 3:
            self.name = args[0]
            self.species = args[1]
            self.age = args[2]
            

    def make_sound(self, sound):
        return "The animal is {} and makes a sound: {}".format(self.name, sound)
    
    
    
# Example usage:
dog = Animal("Buddy", "Dog", 5)
print(dog.name)  # Output: Buddy
print(dog.species)  # Output: Dog
print(dog.age)  # Output: 5
print(dog.make_sound("Woof"))  # Output: The animal is Buddy and makes a sound: Woof