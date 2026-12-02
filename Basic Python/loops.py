#!/usr/bin/env python
# coding: utf-8

# In[1]:


for i in range(5):
    print(i)


# In[2]:


for i in range(1, 6):
    print(i)


# In[3]:


for i in range(2, 11, 2):
    print(i)


# In[4]:


name = "Python"

for letter in name:
    print(letter)


# In[5]:


fruits = ["Apple", "Banana", "Mango"]

for fruit in fruits:
    print(fruit)


# In[6]:


i = 1

while i <= 5:
    print(i)
    i += 1


# In[7]:


for i in range(1, 10):
    if i == 5:
        break

    print(i)


# In[8]:


for i in range(1, 6):
    if i == 3:
        continue

    print(i)


# In[9]:


for i in range(5):
    pass

print("Program completed")


# In[10]:


for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)


# In[11]:


number = int(input("Enter number: "))

for i in range(1, 11):
    print(number, "x", i, "=", number * i)


# In[12]:


number = int(input("Enter number: "))

factorial = 1

for i in range(1, number + 1):
    factorial *= i

print("Factorial:", factorial)


# In[13]:


number = int(input("Enter number: "))

if number <= 1:
    print("Not Prime")
else:
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime Number")


# In[14]:


n = int(input("Enter number of terms: "))

a = 0
b = 1

for i in range(n):
    print(a, end=" ")

    a, b = b, a + b


# In[ ]:




