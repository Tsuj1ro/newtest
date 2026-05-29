#Обчислити кількість парних чисел у списку
spk = [3, 177, -5, 24, 0, 8]
count = 0

for i in spk:
    if i%2 == 0:
        count += 1
        if i == 0:
            count -= 1

print(f"Кількість парних - {count}")