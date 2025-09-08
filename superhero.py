# Base class: Superhero
class Superhero:
    def __init__(self, name, role, city):
        self.name = name
        self.role = role
        self.city = city

    def introduce(self):
        print(f"I am {self.name}, the {self.role} of {self.city}! 🦸‍♂️")

    def use_power(self):
        print(f"{self.name} inspires the youth with leadership! 🌟")


# Polymorphism with movement
class Movement:
    def move(self):
        print("Moving in some way...")

class Walk(Movement):
    def move(self):
        print("Walking 🚶")

class Fly(Movement):
    def move(self):
        print("Flying ✈️")

class Drive(Movement):
    def move(self):
        print("Driving 🚗")


# Simon the superhero with movement abilities
class SimonHero(Superhero):
    def __init__(self, name, role, city, movement: Movement):
        super().__init__(name, role, city)
        self.movement = movement

    def action(self):
        self.introduce()
        self.use_power()
        self.movement.move()


# Create Simon with different movement styles
simon1 = SimonHero("Simon", "Teens Leader", "Ruiru", Walk())
simon2 = SimonHero("Simon", "Teens Leader", "Ruiru", Fly())
simon3 = SimonHero("Simon", "Teens Leader", "Ruiru", Drive())

# Show polymorphism in action
for simon in (simon1, simon2, simon3):
    simon.action()
    print("------")

