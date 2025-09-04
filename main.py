
matrix = [
    [1,2,3], #0
    [4,5,6], #1
    [7,8,9]  #2
]

print(matrix[0][0])
print(matrix[1][2])
print(matrix[2][1])

#changes elements
matrix[0] [1] = 20
print(matrix)

#Looping through 2D list

for row in matrix:
    for value in row:
        print(value, end= " ")
    print()

#adding rows or columns
#add a new row
matrix.append([10,11,12])
print(matrix)

#add a column
for row in matrix:
    row.append(0)
print(matrix)