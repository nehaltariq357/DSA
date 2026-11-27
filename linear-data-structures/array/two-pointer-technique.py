
def find_two_numbers(number,target):
    left = 0
    right = len(number)-1

    while left < right:
        total = number[left] + number[right]

        if total == target:
            return [number[left],number[right]]

        elif total > target:
            right = right -1

        else:
            left = left +1

    return []


numbers = [1,3,5,6,8,11]
# print(find_two_numbers(numbers,9))


def is_palindrome(s):
    left = 0
    right = len(s) - 1

    while left < right:
        if s[left] == s[right]:
            left +=1
            right -=1
        else:
            return False
    return True


word = "madam"

# print(is_palindrome(word))

