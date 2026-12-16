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

# ============ Strings ============
s1 = 'Victor'
s2 = "I wont to say \"hello\" "
print(s1 + s2)  # конкотинация
s3 = "First str\nSecond str \nThird str"
print(s3)

first_name = "Sveta"
last_name = "Svetlaya"
full_name = first_name + " " + last_name

long_str = "Mama "*5
print(long_str)

city ="New York"
temperature = 27
tex = f"Today in {city} the temperature is {temperature} degrees"
print(tex)

word = "Privet"
print(word[0])
print(word[3])
print(word[3:5]) # Возьми элементы начиная с 3 до 5, 5й уже не входит.
print(word[3:]) # Возьми элементы начиная с 3 и до конца
print(word[:5]) # Возьми элементы начиная с начала и до 5го
print(word[1:len(word)]) # Возьми элементы c 1 и до конца
print(word[1:6]) # Возьми элементы c 1 и до конца
print(word[1:]) # Возьми элементы c 1 и до конца
print(word[:-1]) # Возьми с начала и до конца
print(word[::-1]) # Реверс элемент - перевернут зеркально

text1 = "   I like walking  "
text2 = "i like walking"
print(text1)
print(text2)
print(text1.lower()) # Нижний регистр - маленькими буквами текст
print(text2.upper()) # Верхний регистр - все большими буквами
print(text1.title()) # Верхний регистр - все большими буквами
print(text2.title()) # Первые буквы большие
print(text2.capitalize())

print(text1.strip()) # Обрезает пробелы с обоих сторон
print(text1.lstrip()) # Обрезает пробел слева
print(text1.rstrip()) # Обрезает пробелы справа

print(text1.strip().replace('walking', 'hiking')) # Заменить старое значаниена новое

parts = text2.split(' ')
print(parts)
print(" ,".join(parts))
print(text2.find('walking'))
print("abracadabra".count('a')) # Сколько а в слове
print("abracadabra".index('a')) # Находит индекс первого такого элемента и дает результат
print("345678".isdigit()) # Проверка на числа True/Fals
print("345678b".isdigit()) # Проверка на числа True/Fals
print("BfhjbnfjYY".isalpha()) # Проверка на буквы True/Fals

# ---------- Task ----------
# 16.12.2026 ---> "Year: 2026, month: 12, day: 16"

text5 = "16.12.2026"
day, month, year = text5.split(".")
print(f"Year: {year}, month: {month}, day: {day}")


text6 = "16.12.2026"
parts = text6.split(".")
print(f"Year: {parts[2]}, month: {parts[1]}, day {parts[0]}")

text4 = "My name is {} and I'm {} years old.".format("Sveta", 13)
print(text4)










