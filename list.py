fruits = ["apple", "banana", "cherry", "kiwi", "mango", "papaya"]

# fruits[1] = "blackcurrant" # changing the value of the second element of the list

print(fruits) # printing the list
# print(fruits[0]) # printing the first element of the list
# print(fruits[-1]) # printing the last element of the list
# print(fruits[2:5]) # printing elements from index 2 to 4

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(numbers) # printing the list

data = [1, 2.5, "Hello", True, None, [1, 2, 3], (4, 5, 6), {"name": "Sandeep", "age": 30}]
print(data) # printing the list

datas = [25, 5.6, "Sandeep", True] 
age, height, name, is_student = datas # unpacking the list into variables

print("Age:", age) # printing the value of age
print("Height:", height) # printing the value of height
print("Name:", name) # printing the value of name
print("Is Student:", is_student) # printing the value of is_student