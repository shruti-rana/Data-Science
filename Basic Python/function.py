#!/usr/bin/env python
# coding: utf-8

# In[1]:


print("Hello")

len("Python")

max(10, 20, 30)

min(10, 20, 30)

sum([10, 20, 30])


# In[2]:


def greet():
    print("Welcome to Python")

greet()


# In[3]:


def add(a, b):
    print("Addition:", a + b)

add(10, 20)


# In[4]:


def total(*numbers):
    print(sum(numbers))

total(10, 20)
total(10, 20, 30, 40)


# In[5]:


def student(**details):
    print(details)

student(name="Shruti", age=22, course="BCA")


# In[6]:


def show():
    x = 10
    print(x)

show()


# In[7]:


x = 100

def show():
    print(x)

show()


# In[8]:


square = lambda x: x * x

print(square(5))


# In[9]:


add = lambda a, b: a + b

print(add(10, 20))


# In[10]:


check = lambda x: "Even" if x % 2 == 0 else "Odd"

print(check(10))
print(check(7))


# In[11]:


numbers = [1, 2, 3, 4, 5]

result = list(map(lambda x: x * 2, numbers))

print(result)


# In[12]:


numbers = [1, 2, 3, 4, 5, 6, 7, 8]

result = list(filter(lambda x: x % 2 == 0, numbers))

print(result)


# In[14]:


def calculate_percentage(marks):
    total = sum(marks)
    percentage = total / len(marks)

    return percentage

marks = [85, 90, 80, 75, 95]

result = calculate_percentage(marks)

print("Percentage:", result)


# In[ ]:




