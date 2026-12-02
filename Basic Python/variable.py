#!/usr/bin/env python
# coding: utf-8

# In[1]:


print("Hello World")


# In[2]:


name = "Shruti"
age = 22
city = "Vadodara"

print(name)
print(age)
print(city)


# In[5]:


age = 21
marks = 85
year = 2026

print(type(age))


# In[6]:


price = 99.50
percentage = 85.75
temperature = 36.6

print(type(price))


# In[7]:


name = "Shruti"
course = "BCA"

print(type(name))


# In[8]:


is_student = True
is_passed = False

print(type(is_student))


# In[9]:


fruits = ["Apple", "Banana", "Mango"]

print(fruits)


# In[10]:


colors = ("Red", "Green", "Blue")

print(colors)


# In[16]:


numbers = {10, 20, 30, 10}

print(numbers)


# In[17]:


student = {
    "name": "Shruti",
    "age": 22,
    "course": "BCA"
}

print(student)


# In[18]:


a = 10
b = float(a)

print(b)
print(type(b))


# In[19]:


x = "100"

print(int(x))
print(float(x))
print(str(500))
print(list("Python"))


# In[20]:


name = input("Enter your name: ")

print("Welcome", name)


# In[21]:


age = int(input("Enter your age: "))

print("Your age is:", age)


# In[22]:


a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

total = a+b

print("Addition:", total)


# In[23]:


name = input("Enter student name: ")
age = int(input("Enter age: "))
course = input("Enter course: ")
marks = float(input("Enter marks: "))

print("\nStudent Information")
print("Name:",name)
print("Age:",age)
print("Course:",course)
print("Marks:",marks)

