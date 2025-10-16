# Children (age 12 and under): $8
# Adults (age 13 to 64): $15
# Seniors (age 65 and over): $10

# --- Movie Ticket Pricer ---
# Please enter your age: 35
# You fall into the 'Adult' category.
# Your ticket price is: $15

ticket_price = 0
category = ''

while True:
    age = int(input("age: "))

    if age >= 65:
        ticket_price = 10
        category = 'Seniors'
        break
    elif 0 < age <= 12:
        ticket_price = 8
        category = 'Children'
        break
    elif age >= 13:
        ticket_price = 15
        category = 'Adults'
        break
    else:
        print('invalid age please enter valid age')


print("  --- Movie Ticket Pricer ---  ")
print(f'Age: {age}')
print(f'You fall into the {category} category')
print(f'Price: {ticket_price}')
