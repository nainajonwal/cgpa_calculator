num_int = 5      # Integer
num_float = 4.5  # Float

result = num_int + num_float
print(result)         
print(type(result))

num = 10
print(float(num))
print(str(num))

num = 5.75
print(int(num))
print(str(num))

num_str = "25"
print(int(num_str))
print(float(num_str))

my_list = [1, 2, 3, 4]
print(tuple(my_list))

my_tuple = (1, 3, 5, 7)
print(list(my_tuple))

text = "hello"
print(list(text))

pairs = [("name", "Alice"), ("age", 25)]
print(dict(pairs))  

num_str = "148290"
print(int(num_str))

num = 5.99
print(int(num))

print(bool(0))
print(bool(123))
print(bool(""))
print(bool("python"))

#num1 = float(input("Enter the first number: "))
#num2 = float(input("Enter the second number: "))
#print(num1 + num2)

data = "123"
print(int(data) * 2)  

my_set = {1, 2, 3}
print(list(my_set))

my_dict = {
    "key1": "value1",
    "key2": "value2",
    "key3": "value3"
}

empty_dict = {}

# Dictionary with string keys and values
student = {"name": "John", "age": 25, "course": "Python"}

# Dictionary with mixed data types
mixed_dict = {"id": 101, "name": "Alice", "is_student": True, "grades": [85, 90, 95]}

# Nested dictionary
nested_dict = {
    "person1": {"name": "John", "age": 25},
    "person2": {"name": "Alice", "age": 30}
}


student = {"name": "John", "age": 25, "course": "Python"}
print(student["name"]) 
print(student.get("age")) 
print(student.get("address"))  

student = {"name": "John", "age": 25}
student["course"] = "Python"
print(student)  
student["age"] = 26
print(student)  

student = {"name": "John", "age": 25, "course": "Python"}
age = student.pop("age")
print(age)  
print(student) 
last_item = student.popitem()
print(last_item)  
print(student) 
del student["name"]
print(student)  
student.clear()
print(student)  

student = {"name": "John", "age": 25, "course": "Python"}
for key in student:
    print(key)
for value in student.values():
    print(value)
for key, value in student.items():
    print(f"{key}: {value}")

dict1 = {"name": "John", "age": 25}
dict2 = {"course": "Python", "grade": "A"}
dict1.update(dict2)
print(dict1)
merged_dict = dict1 | dict2
print(merged_dict)


text = "hello world"
char_count = {}
for char in text:
    if char in char_count:
        char_count[char] += 1
    else:
        char_count[char] = 1
print(char_count)


phone_book = {
    "John": "123-456-7890",
    "Alice": "987-654-3210",
    "Bob": "456-789-1234"
}
print(phone_book["Alice"])

pi = 3.14
r = int(input("Enter the value for r="))
area = pi*r*r
print("area of circle is",  area)


x1 = ["Apple", "Banana", "Guava", "Grapes", "Mango", "Oranges"]
print(f"I like {x1[0]}")
print(f"I like {x1[1]}")
print(f"I like {x1[3]}")
print(f"I like {x1[4]}")
print(f"I like {x1[5]}")

x1 = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for i in x1 :
    print(f"number{i}")

for i in range (10):
    print(f"number{i}")

x = input("Enter a string : ")
for i in range (len(x)):
    print(f"{x[i]} and {i}")



def arithmetic_operations(a, b):
    print(a + b)
    print(a - b)
    print(a / b)
    print(a * b)
    print(a % b)
    print(a ** b)
p = int(input("Enter the first number: "))
q = int(input("Enter the second number: "))
arithmetic_operations(p, q)


add = lambda x ,y: x + y
w = int (input("Enter the value of first parameter: "))
v = int(input("Enter the value of second parameter: "))
result = add(w, v)
print(result)


def multiplier(n):
    return lambda x: x * n
double = multiplier(2)
print(double(5))  


def multiplier (n):
    return lambda x: x * n
double = multiplier(2)
print(double(5))


numbers =[1, 2, 3, 4]
squared = map(lambda x: x**2, numbers)
print(list(squared))

numbers = [1, 2, 3, 4, 5, 6]
evens = filter(lambda x: x % 2 == 0, numbers)
print(list(evens))

data = [(1, 'apple'), (3, 'banana'), (2, 'cherry')]
sorted_data = sorted(data, key =  lambda x: x[1])
print(sorted_data)

max_num = lambda x, y: x if x > y else y
print(max_num(10, 20))


def fact01(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n *fact01(n - 1)
num = int(input("Enter a number: "))
result = fact01(num)
print(f"The factorial od {num} is {result}")
 

def reverse_string(s):
    if len(s) == 0:
        return ""
    else:
        return s[-1] + reverse_string(s[-1])
print(reverse_string("Vishwakarma"))


def calculate(a ,b):
    sum_ = a + b
    difference = a - b
    product = a * b
    return sum_, difference, product
result = calculate (5, 3)
print(result)


def calculate_dict(a, b):
    return {
        "sum": a + b,
        "difference": a - b,
        "product": a * b
    }
result = calculate_dict(6, 8)
print(result)


def greet(name = "Guest"):
    print(f"Hello, {name}!")
greet("Alice")
greet("Mona")
greet()

x = 6



