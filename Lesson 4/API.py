import requests

# Create a function that sends a GET request to a simple API endpoint and returns the data
#(https://www.ndosiautomation.co.za/APIDEV/groups).
response = requests.get('https://www.ndosiautomation.co.za/APIDEV/groups')

print (response)
print('')
print('Response from API')

#Create a function that takes the API response and saves it into a json file.
groups_response = response.json()
print(groups_response)

#Create a function that reads the saved file, ask the user for a group name to search for,
#and checks whether that group exists in the data.
#If the group is not found, then display an error message.
#If the group is found, display a success message with the group ID.

my_list = groups_response["data"]
group_name = input("\nEnter group name: ")

for group in my_list:
    # print(group)
    print()
    request = {
        'groupID': group["Id"],
        'groupName': group["Name"],
    }

try:
    selected_group = next(
        group for group in my_list
        if group["Name"].lower() == group_name.lower())
    print(f'Group Id is {group["Id"]}')


except Exception as e:
    print(e)
    print("Group not found.")