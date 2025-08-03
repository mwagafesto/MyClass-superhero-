# Base class
class Superhero:
    def __init__(self, name, power, level):
        self.name = name
        self.power = power
        self.__level = level  # Encapsulated attribute

    def show_info(self):
        print(f"Name: {self.name}, Power: {self.power}, Level: {self.__level}")

    def use_power(self):
        print(f"{self.name} uses {self.power}!")

    def get_level(self):  # Encapsulation: controlled access
        return self.__level

    def set_level(self, level):  # Controlled modification
        if level > 0:
            self.__level = level

# Inherited class
class FlyingHero(Superhero):
    def use_power(self):
        print(f"{self.name} flies into the sky using {self.power}! ✈️")

# Another inherited class
class StrengthHero(Superhero):
    def use_power(self):
        print(f"{self.name} lifts a car using {self.power}! 💪")
