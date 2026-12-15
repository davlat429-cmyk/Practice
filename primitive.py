print("========number=======")

# in Pythone, variable is named reference!

count = 100
count_tur = type(count)
print("raqam:", count, count_tur)
print(f"raqamimz: {count} va turi: {count_tur}")


result1 = count.bit_count()  # method
result2 = count.numerator  # state
print(result1, result2)


print("===== string =====")
# METHODS: upper() lower() title() find() replace()

dars = "AI Python FullStack"
result3 = type(dars)
print(f"dars turi: {result3}")

result = dars.title()
print(f"natija: {result}")

result = dars.upper()
print(f"natija: {result}")

result = dars.replace("FullStack", "masterClass")
print(f"natija: {result}")


print("======= boolean =======")
# FUNCTTION > type() input () bool() int() str()

y = input("y ucun value bering: ")
print("Y:", y)

result = y.isnumeric()
print(f"the input value is numeric:{result}")

# TRUTHY > True 100 -10 "MIT"
# FALSY > False 0 "" None

test_falsy = "" or False or None or 0
print("the FALSY", bool(test_falsy))

test_truthy = "JAYCE"
print("the TRUTHY", bool(test_truthy))
