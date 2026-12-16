from math import degrees

fruits = ["apple", "banana", "cherry", "cherry"]
print(fruits)

numbers = [1, 2, 3, 4, 5, 2]
print(numbers)

mix = ["apple", "banana", 1, 7, True, False, None, 56.9]
print(mix)

empty=[]
print(empty)

print("Length mix: ", len(mix))
print(mix[4])
print(mix[-1])
print(mix[::-1])

mix[1] = "cherry"
print(mix)
mix.append("banana")
print(mix)

mix.insert(2, "banana")
print(mix)
mix.remove("banana")
print(mix)

degrees = [109, 2, 34, 56, 90, 78, 0]
print(degrees)
print(sorted(degrees)) # Сортировка по возрастанию. Не изменяет список
print(sorted(degrees, reverse=True)) # Сортировка по убыванию
print(min(degrees), max(degrees), sum(degrees))
print("56 in list? ", 56 in degrees)

degrees.sort()
print(degrees)


# =========== Циклы ============
for fruit in fruits:
    print("I have in my basket: ", fruit)

for index, degree in enumerate(degrees, start=1):
    print(f"{index}: {degree}")

