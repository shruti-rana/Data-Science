#!/usr/bin/env python
# coding: utf-8

# In[15]:


import pandas as pd
import numpy as np

df = pd.read_csv("data.csv")
print(df)


# In[16]:


print("first 10 row:")
print(df.head(10))


# In[17]:


print("shape:")
print(df.shape)


# In[18]:


print("columns:")
print(df.columns)


# In[19]:


print("information:")
print(df.info())


# In[20]:


print("statistical summary:")
print(df.describe())


# In[21]:


print(df.isnull().sum())


# In[23]:


df["Total_Score"] = df["Total_Score"].fillna(df["Total_Score"].mean())

print(df)


# In[24]:


df["Age"] = df["Age"].fillna(df["Age"].median())
print(df)


# In[25]:


df = df.drop_duplicates()
print(df)


# In[27]:


df["Student_Name"] = df["Student_Name"].str.strip()

df["City"] = df["City"].str.strip()

print(df)


# In[29]:


top_students = df[df["Total_Score"]> 80]
print(top_students)


# In[30]:


sorted_students = df.sort_values(
    by="Total_Score",
    ascending=False
)

print(sorted_students)


# In[32]:


city_analysis = df.groupby("City")["Practical_Marks"].mean()

print(city_analysis)


# In[38]:


print("Average Marks:", np.mean(df["Assignment_Score"]))

print("Median Marks:", np.median(df["Total_Score"]))

print("Standard Deviation:", np.std(df["Internal_Marks"]))


# In[39]:


df.to_csv("cleaned_student_data.csv", index=False)

print("Cleaned dataset saved successfully!")


# In[ ]:




