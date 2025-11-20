import time 
matrix1 = [
    [1, 2, 3],
    [4, 5, 6]
]

matrix2 = [
    [7, 8],
    [9, 10],
    [11, 12]
]

rows1 = len(matrix1)        # кількість рядків першої матриці (2)
cols1 = len(matrix1[0])     # кількість стовпців першої матриці (3)
rows2 = len(matrix2)        # кількість рядків другої матриці (3)
cols2 = len(matrix2[0])     # кількість стовпців другої матриці (2)

# Перевірка чи можна множити матриці

if cols1 != rows2:
    print("Помилка: Кількість стовпців першої матриці не дорівнює кількості рядків другої матриці!")
else:
    start1 = time.perf_counter()
    result1 = []
    
    for i in range(rows1):
        row = []
        for j in range(cols2):
            element = 0
            for k in range(cols1):
                element += matrix1[i][k] * matrix2[k][j]
            row.append(element)
        result1.append(row)
end1 = time.perf_counter()
print("Результат множення:")
for row in result1:
    print(row)
t1 = end1 - start1
print("Використано часу для матриць розміром 2 рядки 3 стовпці і 3 рядки 2 стовпці: ", t1*1000)


matrix3 = [
    [1, 2, 3]
]

matrix4 = [
    [7],
    [9],
    [11]
]

rows3 = len(matrix3)        # кількість рядків першої матриці 
cols3 = len(matrix3[0])     # кількість стовпців першої матриці 
rows4 = len(matrix4)        # кількість рядків другої матриці 
cols4 = len(matrix4[0])     # кількість стовпців другої матриці 

# Перевірка чи можна множити матриці

if cols3 != rows4:
    print("Помилка: Кількість стовпців першої матриці не дорівнює кількості рядків другої матриці!")
else:
    start2 = time.perf_counter()
    result2 = []
    
    for i in range(rows3):
        row = []
        for j in range(cols4):
            element = 0
            for k in range(cols3):
                element += matrix3[i][k] * matrix4[k][j]
            row.append(element)
        result2.append(row)
end2 = time.perf_counter()
print("Результат множення:")
for row in result2:
    print(row)
t2 = end2 - start2
print("Використано часу для матриць розміром 1 рядок 3 стовпець і 3 стовпці 1 рядок: ", t2*1000)




matrix5 = [
    [1, 2],
    [4, 5]
]

matrix6 = [
    [7, 8],
    [9, 10]
]

rows5 = len(matrix5)        # кількість рядків першої матриці 
cols5 = len(matrix5[0])     # кількість стовпців першої матриці 
rows6 = len(matrix6)        # кількість рядків другої матриці 
cols6 = len(matrix6[0])     # кількість стовпців другої матриці 

# Перевірка чи можна множити матриці

if cols5 != rows6:
    print("Помилка: Кількість стовпців першої матриці не дорівнює кількості рядків другої матриці!")
else:
    start3 = time.perf_counter()
    result3 = []
    
    for i in range(rows5):
        row = []
        for j in range(cols6):
            element = 0
            for k in range(cols5):
                element += matrix5[i][k] * matrix6[k][j]
            row.append(element)
        result3.append(row)
end3 = time.perf_counter()
print("Результат множення:")
for row in result3:
    print(row)
t3 = end3 - start3
print("Використано часу для матриць розміром 2 рядки 2 стовпці: ", t3*1000)