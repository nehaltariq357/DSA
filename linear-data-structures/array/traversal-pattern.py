# means go through list

marks = [88,72,95,61,79]

#left to right tarversal
#way-1
# for i in marks:
#     print(i)

#way-2

# for i in range(len(marks)):
#     print(marks[i])


# right to left
# 3 ways:

#way-1

# for i in reversed(marks):
#     print(i)


#way-2

# for i in marks[::-1]:
#     print(i)


#way-3

for i in range(len(marks)-1,-1,-1):
    print(marks[i])