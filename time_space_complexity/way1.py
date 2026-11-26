def has_duplicate_slow(numbers):
    for i in range(len(numbers)):
        for j in range(len(numbers)):
            if i !=j and numbers[i] == numbers[j]:
                return True
    return False

numbers = [10,20,30,40,50,10]

result = has_duplicate_slow(numbers)

if result:
    print("found")
else:
    print("not found")

# O (n^2)