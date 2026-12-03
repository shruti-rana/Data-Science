#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np


# In[2]:


num = np.array([10,20,30,40,50])
print(num)


# In[3]:


data = np.array([[10,20,30],[40,50,60]])
print(data)


# In[7]:


num = np.array([10,20,30,40,50])
print(num[0])
print(num[2])
print(num[-1])


# In[9]:


num = np.array([10,20,30,40,50,60])
print(num[1:4])
print(num[2:])
print(num[2:3])
print(num[::4])


# In[11]:


data = np.array([[10,20,30],[40,50,60]])
print(data[0,2])
print(data[1,2])


# In[12]:


a = np.array([1,2,3])
b = np.array([10,20,30])
print(a + b)
print(a - b)
print(a * b)
print(a / b)


# In[15]:


num = np.array([10,20,30,40,50,60])
print("Mean",np.mean(num))
print("Sum",np.sum(num))
print("Median",np.median(num))
print("Standard deviation",np.std(num))
print("Minimum",np.min(num))
print("Maximum",np.max(num))
print("Squreroot",np.sqrt(num))
print("Sort",np.sort(num))


# In[16]:


num = np.array([10,20,30,40,50,60])
new_array = num.reshape(2,3)
print(new_array)


# In[18]:


num = np.array([10,20,30,40,50,60])
print(num.shape)
print(num.size)
print(num.ndim)
print(num.dtype)


# In[ ]:




