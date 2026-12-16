'''FUNCTIONS
(1) DEFINE vs CALL
(2) Parameter vs Arguments
(3) Keyword & default arguments
(4) Scope
'''

print("=====DEFINE (parameter) vs CALL (argument)======")

# build in function > print() type()
# Function - reusable block of code!
# Instead of block {} in JAVA, Python uses indentation!


# DEFINE - build - parameter
def greet(a):
    print(f"Qalay ketyapti, {a}")


def greeting(b):
    print('greeting bajarildi!')
    return f"qandaysen {b}"


# CALL - execute - argument
result1 = greet('JAYCE')
print('natija', result1)

result2 = greeting('DAVLAT')
print('natija2:', result2)


print("====== Keyword & default arguments =======")

# DEFINE


def salom_ber(name, age=22):
    print("salom_ber bajarildi")
    return f"salom {name}, sening yoshing {age}da!"


# CALL
result3 = salom_ber(name="Justin", age=25)
print('natija3:', result3)

result4 = salom_ber("Jayce")
print('natija4:', result4)

print("===== SCOPE ======")
b = 100  # 3


# DEFINE
def calculate(a):  # 2
    c = a * b  # 1
    print(f"c ning natijasi: {c}")


# CALL
calculate(5)
