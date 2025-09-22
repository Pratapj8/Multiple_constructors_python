class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species

    def __init__(self, name, species, age):
        self.name = name
        self.species = species
        self.age = age

    def make_sound(self, sound):
        return "The animal is {} and makes a sound: {}".format(self.name, sound)
    
    
    
# Example usage:
dog = Animal("Buddy", "Dog", 5)
print(dog.name)  # Output: Buddy
print(dog.species)  # Output: Dog
print(dog.age)  # Output: 5
print(dog.make_sound("Woof"))  # Output: The animal is Buddy and makes a sound: Woof