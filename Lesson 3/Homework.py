# Make use of list and dictionaries.Validation of user input is optional.
users = []

# Capture information for 2 users
for i in range(1, 3):
    print(f"\nEnter details for User {i}")

    name = input("Enter name: ")
    age = int(input("Enter age: "))
    height = float(input("Enter height in cm: "))

    # Store user data in a dictionary
    user_data = {
        "name": name,
        "age": age,
        "height": height
    }

    # Add dictionary to list
    users.append(user_data)

# Display each users information in a sentence format. (make use of loops).

for user in users:
    print(
        f"{user['name']} is {user['age']} years old "
        f"and has a height of {user['height']} cm."
    )

# Then calculate and display the total combined height of both users.(make use of a function)
def calculate_total_height(user_list):
    total = 0

    for user in user_list:
        total += user["height"]

    return total

combined_height = calculate_total_height(users)

print(f'The combined height of both users is: {combined_height} cm')