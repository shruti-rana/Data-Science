#!/usr/bin/env python
# coding: utf-8

# In[1]:


fruits = ["Apple", "Banana", "Mango"]

print(fruits)
print(type(fruits))


# In[2]:


fruits = ["Apple", "Banana", "Mango"]

print(fruits[0])   
print(fruits[1])   
print(fruits[2])  


# In[3]:


print(fruits[-1]) 
print(fruits[-2])  


# In[4]:


numbers = [10, 20, 30, 40, 50]

print(numbers[1:4])
print(numbers[:3])
print(numbers[2:])
print(numbers[::-1])


# In[5]:


fruits = ["Apple", "Banana"]

fruits.append("Mango")

print(fruits)


# In[6]:


fruits = ["Apple", "Mango"]

fruits.insert(1, "Banana")

print(fruits)


# In[7]:


a = [1, 2, 3]
b = [4, 5, 6]

a.extend(b)

print(a)


# In[8]:


numbers = [10, 20, 30, 40]

numbers.remove(20)

print(numbers)


# In[9]:


numbers = [10, 20, 30]

numbers.pop()

print(numbers)


# In[10]:


numbers = [50, 10, 40, 20, 30]

numbers.sort()

print(numbers)


# In[11]:


numbers = [1, 2, 3, 4]

numbers.reverse()

print(numbers)


# In[12]:


numbers = [10, 50, 20, 80, 30]

print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
print("Sum:", sum(numbers))
print("Length:", len(numbers))


# In[13]:


numbers = [10, 20, 10, 30, 20, 40]

unique_numbers = list(set(numbers))

print(unique_numbers)


# In[14]:


colors = ("Red", "Green", "Blue")

print(colors)
print(type(colors))


# In[15]:


colors = ("Red", "Green", "Blue")

print(colors[0])
print(colors[1])
print(colors[-1])


# In[16]:


numbers = (10, 20, 30, 40, 50)

print(numbers[1:4])


# In[17]:


a = (10,)
print(type(a))


# In[18]:


numbers = {10, 20, 30, 10, 20}

print(numbers)


# In[19]:


A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print(A | B)
print(A & B)
print(A - B)
print(A ^ B)


# In[20]:


student = {
    "name": "Shruti",
    "age": 22,
    "course": "BCA",
    "marks": 67
}

print(student)


# In[21]:


student = {
    "name": "Shruti",
    "Python": 75,
    "Java": 68,
    "SQL": 70
}

total = student["Python"] + student["Java"] + student["SQL"]

percentage = total / 3

print("Student:", student["name"])
print("Total:", total)
print("Percentage:", percentage)


# In[ ]:




