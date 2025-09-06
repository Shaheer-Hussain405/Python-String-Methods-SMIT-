text = "Hello World"
print(text)

print(text.upper())   # "HELLO WORLD"
print(text.lower())   # "hello world"

data = "   Python   "
print(data.strip())   # "Python"

print(text.replace("World", "Shaheer"))  # "Hello Shaheer"

fruits = "apple,banana,mango"
print(fruits.split(","))   # ['apple', 'banana', 'mango']

words = ["I", "love", "Python"]
print(" ".join(words))   # "I love Python"

print(text.find("World"))   # 6
print(text.index("World")) # 6 error when not found

print(text.count("l"))   # 3
 
print("python".capitalize())   # "Python"

msg = "Programming"
print(msg[0:6])   # "Progra"
print(msg[-3:])   # "ing"


# Submitted By SHAHEER HUSSAIN