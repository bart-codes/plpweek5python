class Superhero:
    def __init__(self, name, power, city):
        self.name = name
        self.power = power
        self.city = city

    def introduce(self):
        return f"I am {self.name}, protector of {self.city}!"

    def use_power(self):
        return f"{self.name} uses {self.power}!"

# Inheritance layer
class FlyingSuperhero(Superhero):
    def __init__(self, name, power, city, flight_speed):
        super().__init__(name, power, city)
        self.flight_speed = flight_speed

    def fly(self):
        return f"{self.name} flies at {self.flight_speed} km/h!"

    # Polymorphism: override use_power
    def use_power(self):
        return f"{self.name} soars and uses {self.power}!"

# Example usage
if __name__ == "__main__":
    hero = Superhero("Shadow", "Invisibility", "Metro City")
    flyer = FlyingSuperhero("Skyhawk", "Wind Blast", "Sky City", 500)

    print(hero.introduce())
    print(hero.use_power())
    print(flyer.introduce())
    print(flyer.use_power())
    print(flyer.fly())