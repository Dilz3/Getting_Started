import requests
import json

# Create a function that sends a GET request to a simple API endpoint and returns the data
#(https://www.ndosiautomation.co.za/APIDEV/groups).
response = requests.get('https://www.ndosiautomation.co.za/APIDEV/groups')
print('')
print('Response from API')
groups_response = response.json()
print(groups_response)

#Create a function that takes the API response and saves it into a json file.
filename="API_response.json"
with open(filename, 'w', encoding='utf-8') as f:
            json.dump(groups_response, f, ensure_ascii=False, indent=4)
print('')
print(f"Successfully saved to {filename}")

#Create a function that reads the saved file, ask the user for a group name to search for,
#and checks whether that group exists in the data.
#If the group is not found, then display an error message.
#If the group is found, display a success message with the group ID.

my_list = groups_response["data"]
group_name = input("\nEnter group name: ")

with open(filename, 'r') as file:
    contents = file.read()
    print()

for group in my_list:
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


