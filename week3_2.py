resoult = 0

while True:
    user_input = input("number: ")
    if user_input == 'done':
        break
    else:
        resoult += int(user_input)
print(resoult)