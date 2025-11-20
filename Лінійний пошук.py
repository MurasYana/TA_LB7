import time
print("Розмір 10")
list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]                 #найкращий спосіб знаходження числа 1, середній число 5, найгірший число 10
search = int(input())
while search > len(list):
    print("Введіть коректне значення: ")
    search = int(input())
start1 = time.perf_counter()
for index in range(len(list)):
    if list[index] == search:
        end1 = time.perf_counter()
        print("Шукане значення знайдено за ", index, " індексом")
        break

t1 = end1 - start1
print("Витрачено часу: ", t1 * 1000)

count1 = 0
for index in range(len(list)):
    count1 += 1
    count1 += 1
    if list[index] == search:
        break

print("Кілкість дій: ", count1)

print("Розмір 20")
list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20] #найкращий спосіб знаходження числа 1, середній число 11, найгірший число 20
search = int(input())
while search > len(list1):
    print("Введіть коректне значення: ")
    search = int(input())
start2 = time.perf_counter()
for index in range(len(list1)):
     if list1[index] == search:
        end2 = time.perf_counter()
        print("Шукане значення знайдено за ", index, " індексом")
        break

t2 = end2 - start2
print("Витрачено часу: ", t2 * 1000)

count2 = 0
for index in range(len(list1)):
    count2 += 1
    count2 += 1
    if list1[index] == search:
        break

print("Кілкість дій: ", count2)

print("Розмір 50")
list2 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
        21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 
        41, 42, 43, 44, 45, 46, 47, 48, 49, 50]  #найкращий спосіб знаходження числа 1, середній число 25, найгірший число 50
search = int(input())
while search > len(list2):
    print("Введіть коректне значення: ")
    search = int(input())
start3 = time.perf_counter()
for index in range(len(list2)):
    if list2[index] == search:
        end3 = time.perf_counter()
        print("Шукане значення знайдено за ", index, " індексом")
        break

t3 = end3 - start3
print("Витрачено часу: ", t3 * 1000)

count3 = 0
for index in range(len(list2)):
    count3 += 1
    count3 += 1
    if list2[index] == search:
        break

print("Кілкість дій: ", count3)



