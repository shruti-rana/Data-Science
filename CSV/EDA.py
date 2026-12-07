#!/usr/bin/env python
# coding: utf-8

# In[6]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# In[7]:


df = pd.read_csv("data.csv")

print(df)


# In[8]:


df.sample(5)


# In[9]:


df.describe()


# In[10]:


print(df.isnull().sum().sum())


# In[12]:


df["Gender"] = df["Gender"].fillna(
    df["Gender"].mode()[0]
)
print(df)


# In[14]:


df["Internal_Marks"] = pd.to_numeric(
    df["Internal_Marks"],
    errors="coerce"
)
print(df)


# In[16]:


print(df[df["Internal_Marks"].isna()])


# In[17]:


print("Mean:")
print(df.select_dtypes(include="number").mean())

print("Median:")
print(df.select_dtypes(include="number").median())

print("Mode:")
print(df.mode().iloc[0])

print("Variance:")
print(df.select_dtypes(include="number").var())

print("Standard Deviation:")
print(df.select_dtypes(include="number").std())


# In[19]:


print(df.groupby("Gender")["Total_Score"].mean())


# In[20]:


print(df.groupby("City")["Student_ID"].count())


# In[22]:


print(df.groupby("City")["Total_Score"].max())


# In[ ]:




