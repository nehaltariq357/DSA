

def find_name(name,target):
    left = 0
    right = len(name) -1

    while left <=right:
        middle = (left + right) //2

        if name[middle] == target:
            return middle
        elif name[middle] < target:
            left = middle +1
        else:
            right = middle -1
        return -1

names = ["Ali","Hamza","Ahmed"]
target_name = "Hamza"
result = find_name(names,target_name)

if result != -1:
    print("found")
else:
    print("not found")