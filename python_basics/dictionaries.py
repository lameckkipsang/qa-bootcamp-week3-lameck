# create dict

person = {
    'first_name': 'John',
    'last_name': 'Doe',
    'age': 30 
}

print (person, type(person))

#use constructor
person2 = dict(first_name='Sara', last_name='Williams')

print(person2, type(person2))

# Get value
print(person['first_name'])
print(person.get('last_name'))

# Add key/value
person['phone'] = '555-555-5555'

# Get dict keys
print(person.keys())
# Get dict items
print(person.items())

print(person)

# copy dict
person2 = person.copy()
person2['city'] = 'Boston'

print(person2)

# Remove an item
del(person['age'])
person.pop('phone')

print(person)

# clear
person.clear()

print(person)

# Get length
print(len(person2))

# list of dict
people = [
    {'name': 'Martha', 'age': 30},
    {'name': 'Kevin', 'age': 25}
]
print(people[1]['name'])


