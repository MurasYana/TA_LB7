# середній випадок пошук максимуму
import time
list = [1, 2, 14, 5, 7, 6, 32, 7, 4, 3 , 8, 8, 4]
count = 0
max = list[0]
count += 1
for number in list:
    count += 1 #перегляд деякого елемента
    count += 1 #порівння
    if number > max:
        max = number
        count += 1  #присвоєння

print("Кількість дій у середньому випадку", count)
print("Максимум - ", max)


start = time.perf_counter()
max = list[0]    
for number in list:
    if number > max:
        max = number

end = time.perf_counter()
t = end - start
print("Витрачений час у середньому випадку - ", t * 1000)

#найкращий випадок
list1 = [32, 14, 8, 7, 6, 5, 4, 3, 2, 1]
count1 = 0
max1 = list1[0]
count1 += 1
for number in list1:
    count1 += 1
    count1 += 1
    if number > max1:
        max1 = number
        count1 = 0
print("Кількість дій у найкращому випадку", count1)
print("Максимум - ", max1)

start1 = time.perf_counter()
max1 = list1[0]
for number in list1:
    if number > max1:
        max1 = number
end1 = time.perf_counter()

t1 = end1 - start1
print("Витрачений час у найкращому випадку - ", t1 * 1000)


#найкгірший випадок
list2 = [1, 2, 3, 4, 5, 6, 7, 8, 14, 32]
count2 = 0
max2 = list2[0]
count2 += 1
for number in list2:
    count2 += 1
    count2 += 1
    if number > max2:
        max2 = number
        count2 += 1

print("Кількість дій у найгіршому випадку", count2)
print("Максимум - ", max2)


start2 = time.perf_counter()
max2 = list2[0]
for number in list2:
    if number > max2:
        max2 = number
end2 = time.perf_counter()

t2 = end2 - start2
print("Витрачений час у найгіршому випадку - ", t2 * 1000)
