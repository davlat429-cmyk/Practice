''' CLASS
    (1) What is class
    (2) Ordinary vs static properties
    (3) Special methods
'''
print("===== What is class =====")
# class - blueprint for object creation!
# structure › state constructor and methods


class Person():
    # state
    message = "class state property"

    # Constuctor
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Methods

    def tanishuv(self):
        print(f"{self.name} dedi: qandaysen ozi!!")

    def yoshing(self):
        print(f"{self.name} dedi mening yoshim {self.age}!")

    @classmethod
    def explain(cls):
        print("static method property executed!")


person1 = Person("Jutsin", 25)
person2 = Person("Jayce", 22)
person3 = Person("John", 21)

# ordinary state
print("person1.anem:", person1.name)

# ordinary method
person1.tanishuv()
person2.yoshing()


print("===== Ordinary vs statics properties =====")

# static state
new_message = Person.message
print("new_message:", new_message)

# static method
Person.explain()

print("===== special/magic methods =====")
# Pthons most common special methods are below:
# __init__ __new__ __str__ __call__ __getitem__ __eq__ __len__ ...


class Car():
    # State
    description = "this class makes cars"

    # Constructors
    def __new__(cls, *args):
        print("*__new__*")
        return super().__new__(cls)

    def __init__(self, name, year):
        self.name = name
        self.year = year

    # methods
    def start_engine(self):
        print(f" {self.name} started engine!")

    def stop_engine(self):
        print(f" {self.name} stopped engine!")

    def __str__(self):
        return f"the car.name: {self.name} was produced in {self.year} year!"

    def __call__(self):
        print("Object called as Function!")
        return True


my_car = Car("Supra", 2025)
my_car.start_engine()
my_car.stop_engine()

print("-------")
your_car = Car("AstonMartin", 2026)
print(your_car)
response = your_car()  # CALL # look like function
print("javob:", response)
