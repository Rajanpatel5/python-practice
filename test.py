a = "Hello"
b = "World"

result = a + " " + b
print(result)

# + operator
s1 = "Python"
s2 = "Java"
print(s1 + " & " + s2)

# join()
languages = ["Python", "Java", "C++"]
print(" , ".join(languages))


name = "Python"
print(name[0])   # P
print(name[3])   # h

text = "Hello"
print(len(text))

msg = "hello world"
print(msg.upper())

msg = "HELLO"
print(msg.lower())

text = "I like Java"
print(text.replace("Java", "Python"))

data = "apple,banana,mango"
result = data.split(",")
print(result)

text = "Python Programming"
print(text.startswith("Python"))

file = "data.csv"
print(file.endswith(".csv"))

text = "   hello world   "
print(text.strip())

text = "Python Programming"
print(text.find("Program"))

text = "banana"
print(text.count("a"))

word = "Python"
print(word.isalpha())

num = "12345"
print(num.isdigit())

word = "madam"

if word == word[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome") 


text = "Python"
print(text[::-1])

name = "Rajan"
age = 22

print(f"My name is {name} and my age is {age}")

text = "Python Programming"

print(text[0:6])   # Python
print(text[7:18])  # Programming

text = "hello!!!"

result = text.replace("!", "")
print(result)
