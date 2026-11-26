
numbers = [10,22,35,22,48]

def find_duplicate(numbers):
    for i in range(len(numbers)):
        for j in range(len(numbers)):
            if i != j and numbers[i] == numbers[j]:
                return True
    return False

result = find_duplicate(numbers)

if result:
    print("found")
else:
    print("not found")
        


# currently skipping