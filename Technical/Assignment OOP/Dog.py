class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    # Getter methods
    def get_name(self):
        return self.name

    def get_breed(self):
        return self.breed

    # Setter methods
    def set_name(self, name):
        self.name = name

    def set_breed(self, breed):
        self.breed = breed


# Creating objects
d1 = Dog("Tommy", "Labrador")
d2 = Dog("Bruno", "German Shepherd")

# Getting original values
print("Original Details:")
print(d1.get_name(), d1.get_breed())
print(d2.get_name(), d2.get_breed())

# Updating values using setters
d1.set_name("Rocky")
d1.set_breed("Golden Retriever")

d2.set_name("Max")
d2.set_breed("Bulldog")

# Getting updated values
print("\nUpdated Details:")
print(d1.get_name(), d1.get_breed())
print(d2.get_name(), d2.get_breed())