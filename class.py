# Base class: Superhero
class Superhero:
    def __init__(self, name, power, city):
        self.name = name
        self.__power = power  # Encapsulated attribute
        self.city = city

    # Public method to access private attribute
    def reveal_power(self):
        return f"{self.name}'s superpower is {self.__power}."

    def fight_crime(self):
        print(f"{self.name} is fighting crime in {self.city}!")

# Inherited class: Villain
class Villain(Superhero):
    def __init__(self, name, power, city, evil_plan):
        super().__init__(name, power, city)
        self.evil_plan = evil_plan

    def reveal_plan(self):
        print(f"{self.name}'s evil plan: {self.evil_plan}")

# Creating objects
hero = Superhero("Thunderbolt", "Lightning Strike", "Metro City")
villain = Villain("Shadow", "Invisibility", "Metro City", "Steal the city's gold")

# Using methods
print(hero.reveal_power())
hero.fight_crime()
villain.fight_crime()
villain.reveal_plan()

#Activity 2: Polymorphism Challenge 🎭
# Base class
class Vehicle:
    def move(self):
        pass  # Placeholder for polymorphism

# Derived classes
class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing ⛴️")

# Using polymorphism
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
