# name = input("Введіть ваше ім’я: ")
# surname = input("Введіть ваше прізвище: ")

# print(f"Привіт, {name} {surname}! Бажаю файного дня!")

#ДРУГЕ Завдання

# num1 = float(input("Введіть 1 число: "))
# num2 = float(input("Введіть 2 число: "))
# num3 = float(input("Введіть 3 число: "))

# average = (num1 + num2 + num3) / 3

# print(f"Середнє арифметичне введених чисел: {average}")

#ТРЕТЄ Завдання

# age = int(input("Введіть ваш вік: "))

# if age < 7:
#     print("малий")
# elif 7 <= age <= 13:
#     print("школнік")
# elif 14 <= age <= 17:
#     print("підліток")
# else:
#     print("дорослий")

#ЧЕТВЕРТЕ Завдання

# number = int(input("Введіть число: "))

# if number % 3 == 0 and number % 5 == 0:
#     print("Число ділиться на 3 і на 5 одночасно.")
# else:
#     print("Число не ділиться на 3 і на 5 одночасно.")

#П’ЯТЕ Завдання

# number = int(input("Введіть число: "))

# for i in range(1, 13):
#     print(f"{number} x {i} = {number * i}")

# ШОСТЕ Завдання

# word = input("Введіть слово: ")
# word = ""

# for char in word:
#     word = char + word

# print(word)

# СЬОМЕ Завдання

# films = ["La haine", "Cherry", "war dogs", "The Dark Knight", "Pulp Fiction", "The Godfather"]
# print("Список фільмів:")
# for i in range(len(films)):
#     print(f"{i + 1}. {films[i]}")
# print("фільми з парними номерами:")
# for i in range(1, len(films), 2):
#     print(f"{i + 1}. {films[i]}")

# Восьме Завдання

# foods = []

# for i in range(5):
#     food = input(f"фейворіт фудс {i + 1}: ")
#     foods.append(food)
# print("фейворіт фуд:")
# for food in foods:
#     print(food)
# print("к. фудс:",len(foods))
# print("фуд на 3 місці:",foods[2])

# ДЕВ’ЯТЕ Завдання

questions = [
    ["Яка тварина є найбільшою у світі?", "кит"],
    ["Скільки лап у павука?", "8"],
    ["Яка планета найближча до Сонця?", "меркурій"],
    ["Столиця України?", "київ"],
    ["Який птах не вміє літати?", "пінгвін"]
]

score = 0

for i in range(len(questions)):
    answer = input(f"{i + 1}. {questions[i][0]} ")

    if answer.lower() == questions[i][1]:
        score += 1

percent = (score / len(questions)) * 100

print("Результат вікторини:")
print("Правильних відповідей:", score)
print("Відсоток:", percent, "%")

#не хватило часу😢😭




