# Capture information of 2 users. This information includes their name, age and height (in cm).
name1 = input('enter first name')
name2 = input('enter second name')

age1 = int(input ('enter age1'))
age2 = int(input ('enter age2'))
#age1 = int(age1)
#age2 = int(age2)

height1 = float(input('enter height1'))
height2 = float(input('enter height2'))
#height1 = float(height1)
#height2 = float(height2)
print()

# Display each user&amp;#039;s information in a sentence format.
print(f'{name1} is {age1} year(s) old and is {height1} cm in height')
print()
print(f'{name2} is {age2} year(s) old and is {height2} cm in height')

# Then calculate and display the total combined height of both users.
print()
print(f'The combined height of both users is :{height1+height2} cm')


