import time
#сумування матриць
matrix1 = [
    [1, 2, 3],
    [4, 15, -6],
    [7, 18, 9]
]

matrix2 = [
    [9, 8, 7],
    [6, 5, 42],
    [3, -2, 1]
]
result1 = []
count1 = 0
start1 = time.perf_counter()
for i in range(len(matrix1)):
    count1 += 1
    row = []
    count1 += 1
    for j in range(len(matrix1[0])):
        count1 += 1
        row.append(matrix1[i][j] + matrix2[i][j])
        count1 += 1
    result1.append(row)
    count1 += 1
end1 = time.perf_counter()
print("Результат сумування:")
for row in result1:
    print(row)

t1 = end1 - start1
print("Кількість операцій: ", count1)
print("Витрачений час для 3 на 3: ", t1*1000)

#2 на 2
matrix3 = [
    [1, 2],
    [4, 15]
]

matrix4 = [
    [9, 8],
    [6, 5]
]
result2 = []
count2 = 0
start2 = time.perf_counter()
for i in range(len(matrix3)):
    count2 += 1
    row = []
    count2 += 1
    for j in range(len(matrix3[0])):
        count2 += 1
        row.append(matrix3[i][j] + matrix4[i][j])
        count2 += 1
    result2.append(row)
    count2 += 1
end2 = time.perf_counter()
print("Результат сумування:")
for row in result2:
    print(row)

t2 = end2 - start2
print("Кількість операцій: ", count2)
print("Витрачений час для 2 на 2: ", t2*1000)

#4 на 4
matrix5 = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
    [13, 14, 15, 16]
]

matrix6 = [
    [16, 15, 14, 13],
    [12, 11, 10, 9],
    [8, 7, 6, 5],
    [4, 3, 2, 1]
]
result3 = []
count3 = 0
start3 = time.perf_counter()
for i in range(len(matrix5)):
    count3 += 1
    row = []
    count3 += 1
    for j in range(len(matrix5[0])):
        count3 += 1
        row.append(matrix5[i][j] + matrix6[i][j])
        count3 += 1
    result3.append(row)
    count3 += 1
end3 = time.perf_counter()
print("Результат сумування:")
for row in result3:
    print(row)

t3 = end3 - start3
print("Кількість операцій: ", count3)
print("Витрачений час для 4 на 4: ", t3*1000)



