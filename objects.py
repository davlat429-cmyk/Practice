'''OBJECTS
    (1) What is Object
    (2) Iterable objects & RANGE
    (3) DICTIONARy
    (4) Error Handling system
'''

import array  # package/module
import math
from math import ceil, asin

print("======What is Object=======")
# And object has state and Method Properties
# everything is object in Pyhton!

print(type("Hello World"))
print(type(100))
print(type(True))
print(type(array))
print(type(math))

# PARADIGMS > OOP & Functional Programming
# OOP 4 Concepts > Abstaction | Encapsulation | Inheritance | Polimorphism

result = math.ceil(4.2)  # CALL
print("natija:", result)

result1 = ceil(95.5)
print("natija1:", result1)


print("====== ERROR Handling System=======")

car_dict = dict(name="Tayota", year=2026, electric=False)

try:
    print("Passed here")
    a = car_dict.speed
    result = car_dict["year"]
    print("natija:", result)
except Exception as err:
    print("General Error:", err)

else:
    print("Executed Sucessfully withour Error barakalla")
finally:
    print("final closing logic")
