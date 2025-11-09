def sort_dicts_by_key(data, key):
    return sorted(data, key=lambda x: x[key])

data = [{'name':'Alice','age':25}, {'name':'Bob','age':22}, {'name':'Charlie','age':30}]
sorted_data = sort_dicts_by_key(data, 'age')
print(sorted_data)
