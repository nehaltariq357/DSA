

def eat_mango(count):
    if count == 0:
        print("Hand is empty. Done")
        return
    print(f"I have {count} mongoes. eating one")
    eat_mango(count-1)

eat_mango(3)