a1="-"*69
print(a1)
#CLASSES AND OBJECTS
class Vehicle:
    def __init__(self, make, model):
        self.make = make
        self.model = model

    def moves(self):
        print('Moves along..')

    def get_make_model(self):
        print(f"I'm a {self.make} {self.model}.")

my_car = Vehicle('Tesla', 'Model 3')
# print(my_car.make)
# print(my_car.model)
my_car.get_make_model()
my_car.moves()

your_car = Vehicle('Cadillac', 'Escalade')
your_car.get_make_model()
your_car.moves()

print(a1)
#INSTANCE ATTRIBUTES
#Each object has its own instance attributes
print("My car make : ",my_car.make)
print("Your car make : ",your_car.make)

#Modifying instance attributes
my_car.make = "BMW"
print("Updated car make : ",my_car.make)
print("Your car make : ",your_car.make)

#Adding new instance attributes
my_car.color = "Black"
print("My car color : ",my_car.color)

print(a1)
#CLASS ATTRIBUTES
class Animal:
    species = "Mammal"

    def __init__(self, name):
        self.name = name

    def describe(self):
        print(f"{self.name} is a {self.species}.")

dog = Animal("Buddy")
cat = Animal("Whiskers")
dog.describe()
cat.describe()

#Changing a class attribute
Animal.species = "Warm-blooded animal"
dog.describe()
cat.describe()

#Instance attribute can override a class attribute
dog.species = "Canine"
dog.describe()
cat.describe()

print(a1)
#INSTANCE METHODS
class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print(f"Hello, my name is {self.name}.")

person1 = Person("Dave")
person2 = Person("Sara")
person1.greet()
person2.greet()

print(a1)
#METHODS WITH PARAMETERS
class Calculator:
    def add(self, a, b):
        return a + b

    def multiply(self, a, b):
        return a * b

calc = Calculator()
print("Addition : ",calc.add(5, 3))
print("Multiplication : ",calc.multiply(5, 3))

print(a1)
#THE __str__() METHOD
class Car:
    def __init__(self, make, model):
        self.make = make
        self.model = model

    def __str__(self):
        return f"{self.make} {self.model}"

car = Car("Toyota", "Camry")
print("Car : ",car)


print(a1)
#INHERITANCE
#A child class inherits attributes and methods from a parent class

class Airplane(Vehicle):
    def __init__(self, make, model, faa_id):
        super().__init__(make, model)
        self.faa_id = faa_id

    def moves(self):
        print('Flies along..')

class Truck(Vehicle):
    def moves(self):
        print('Rumbles along..')

class GolfCart(Vehicle):
    pass

cessna = Airplane('Cessna', 'Skyhawk', 'N-12345')
mack = Truck('Mack', 'Pinnacle')
golf_wagon = GolfCart('Yamaha', 'GC100')

#Airplane
cessna.get_make_model()
cessna.moves()
print("FAA ID : ",cessna.faa_id)

#Truck
mack.get_make_model()
mack.moves()

#GolfCart
golf_wagon.get_make_model()
golf_wagon.moves()
print(a1)

#POLYMORPHISM
#Different classes can have methods with the same name but different behaviour

for v in (my_car, your_car, cessna, mack, golf_wagon):
    v.get_make_model()
    v.moves()
print(a1)