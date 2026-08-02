#dictionaries 

dict1 = {'name':'John', 'age':25, 'city':'New York'}
print(dict1['name'])  # Output: John
print(dict1.get('age'))  # Output: 25
print(dict1.get('city'))  # Output: New York
print(dict1.get('country', 'Not Found'))  # Output: Not Found
print(dict1.keys())  # Output: dict_keys(['name', 'age', 'city'])
print(dict1.values())  # Output: dict_values(['John', 25, 'New York'])

#adding items to a dictionary
dict1['country'] = 'USA'
print(dict1)  # Output: {'name': 'John', 'age': 25, 'city': 'New York', 'country': 'USA'}

#within key(), is it value or pair of values?
# The keys() method returns a view object that displays a list of all the keys in the dictionary.

#json
json_data = '{"name": "John", "age": 30, "city": "New York"}'
import json
parsed_data = json.loads(json_data)
print(parsed_data['name'])  # Output: John
print(parsed_data['age'])  # Output: 30
print(parsed_data['city'])  # Output: New York


#converting dictionary to json
dict2 = {'name': 'Alice', 'age': 28, 'city': 'Los Angeles'}
json_string = json.dumps(dict2)
print(json_string)  # Output: {"name": "Alice", "age": 28, "city": "Los Angeles"}   

#pip install requests?

#pip install requests


#APIs

#http methods: 

#post method: used to send data to the server to create/update a resource. The data sent to the server with POST is stored in the request body of the HTTP request. 

#making http requests using requests library
import requests
