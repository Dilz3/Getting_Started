# Update your lesson 1 homework to capture information of 2 users. This information includes their name, age and height (in cm).

name1 = input('enter name for user1')
age1 = int(input ('enter age for user1'))
height1 = float(input('enter height for user1'))


name2 = input('enter name for user2')
age2 = int(input ('enter age for user2'))
height2 = float(input ('enter height for user2'))

# Make use of list and dictionaries.Validation of user input is optional.
user_data1 ={
'Your name is ' : name1,
'Your age is' : age1,
'Your height is' : height1,
}

user_data2 = {
'Your name is' : name2,
'Your age is' : age2,
'Your height is' : height2,
}

# Display each user&amp;#039;s information in a sentence format. (make use of loops).
for users in [user_data1, user_data2]:
    print(users)

print()

# Then calculate and display the total combined height of both users.(make use of a function)
print(f'The combined height of both users is:')
def add(height1, height2):
    return height1 + height2

sum_of_height = add ( height1, height2)
print(f' {sum_of_height} cm')

