my_dict = []

my_dict = {1: 'apple', 2: 'ball'}

my_dict = {'name': 'Roahan', 1: [2, 4, 3]}

my_dict = {'Name': 'Roahan', 'Age': 15}

print(my_dict['Name'])
print(my_dict.get('Age'))

my_dict['Age'] = 16
print(my_dict)

my_dict['Address'] = 'Perth'
print(my_dict)

my_dict.pop('Age')
print(my_dict)

print("Address :", my_dict.get('Address'))

my_dict.clear()
print(my_dict)