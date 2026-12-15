# ============ Типы данных ============
from enum import unique

age = 18 #integer
price = 18.8 #float
name = 'Sveta' #string строка
is_name = True #bool

fruits = ["apple", "banana", "cherry"]
ages =[18, 18, 18]
person = {
    "name" : "Sveta",
    "age" : 18,
}
coordinates = (78.89, 51.81)
unique_numbers = {1,2,6,2,7,1,5}

print(type(age))
print(type(coordinates))
print(type(name))
print(type(unique_numbers))
print(type(person))
print(unique_numbers)

