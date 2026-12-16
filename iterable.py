print("====== Iterable objects & RANGE =======")
# Iterable objects > string dict tuple list range map filter

# text = "JAYCE"
# for letter in text:
#     print(f"HARF: {letter}")
range_obj = range(5)
print("range_obj:", range_obj)

for letter in "JAYCE":
    print(f"HARF: {letter}")
for ele in range_obj:
    print(f"element: {ele}")


print("====== DICTIONARY =======")
# Dictionary is JSON object!
person = {"name": "Jayce", "age": 22, "single": True}
person_obj = dict(name="Jayce", age=22, single=True)

print(f"the person: {person}")
print(f"the person_obj: {person_obj}")

# method:get
# name = person_obj["name"]
name = person_obj.get("name")
hobby = person_obj.get("hobby")
balance = person_obj.get("balance", 200)
print(f"the Name: {name}, hobby: {hobby} and balance: {balance}")

del person_obj["single"]
for key in person_obj:
    print(f"the keylar: {key} => value {person_obj[key]}")
