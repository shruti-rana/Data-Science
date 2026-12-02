#!/usr/bin/env python
# coding: utf-8

# In[1]:


a = 10
b = 3

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)


# In[2]:


a = 10
b = 20

print(a == b)
print(a != b)
print(a < b)
print(a > b)
print(a <= b)
print(a >= b)


# In[3]:


age = 22

print(age>18 and age<30)
print(age<18 or age>30)
print(not age>18)


# In[4]:


x = 10

x += 5
print(x)

x *= 2
print(x)


# In[5]:


fruits = ["Apple", "Banana", "Mango"]

print("Apple" in fruits)
print("Orange" not in fruits)


# In[6]:


a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(a is b)  # True
print(a is c)  # False
print(a == c)  # True


# In[7]:


a = 5 
b = 3

print(a & b)
print(a | b)
print(a ^ b)
print(a << b)


# In[8]:


age = 20

if age >= 18:
    print("You are eligible to vote")


# In[9]:


age = 16

if age >= 18:
    print("Eligible")
else:
    print("Not eligible")


# In[10]:


marks = 85

if marks >= 90:
    print("Grade A+")
elif marks >= 80:
    print("Grade A")
elif marks >= 70:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Fail")


# In[11]:


age = 21
has_id = True

if age >= 18:
    if has_id:
        print("Entry allowed")
    else:
        print("ID required")
else:
    print("Entry not allowed")


# In[12]:


number = int(input("Enter a number: "))

if number % 2 == 0:
    print("Even number")
else:
    print("Odd number")


# In[13]:


number = int(input("Enter a number: "))

if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")


# In[14]:


a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

operator = input("Enter operator (+, -, *, /): ")

if operator == "+":
    print("Result:", a + b)

elif operator == "-":
    print("Result:", a - b)

elif operator == "*":
    print("Result:", a * b)

elif operator == "/":
    if b != 0:
        print("Result:", a / b)
    else:
        print("Cannot divide by zero")

else:
    print("Invalid operator")


# In[ ]:





# In[ ]:




