#1 
text = "Вивчати програмування на Python дуже цікаво"
words = text.split()

for index, word in enumerate(words, start=1):
    print(f"{index}: {word}")
#2
items = ["яблуко", "банан", "яблуко", "груша", "банан", "ківі"]
unique_items = []
first_indices = []

for index, item in enumerate(items):
    if item not in unique_items:
        unique_items.append(item)
        first_indices.append(index)

print("Унікальні елементи:", unique_items)
print("Індекси перших входжень:", first_indices)

#3
continents = ["Північна Америка", "Південна Америка"]
eastern_continents = ["Євразія", "Африка", "Австралія", "Антарктида"]

continents.extend(eastern_continents)
continents.sort()

print("Усі материки за алфавітом:")
for continent in continents:
    print("-", continent)

#4
students = [
    ["Андрій", "Коваленко"],
    ["Олена", "Шевченко"],
    ["Андрій", "Бондаренко"],
    ["Марія", "Ткаченко"],
    ["Андрій", "Мельник"]
]

andrii_count = 0
for student in students:
    if student[0] == "Андрій":
        andrii_count += 1

print("Кількість студентів з іменем Андрій:", andrii_count)
