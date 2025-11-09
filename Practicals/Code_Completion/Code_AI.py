data = [{'name':'Alice','age':25}, {'name':'Bob','age':22}, {'name':'Charlie','age':30}]
sorted_data = sorted(data, key=lambda person: person['age'])
print(sorted_data)
