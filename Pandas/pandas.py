#!/usr/bin/env python
# coding: utf-8

# In[3]:


get_ipython().system('pip install pandas')


# In[4]:


import pandas as pd
data = pd.Series([45,60,70,80])
print(data)


# In[6]:


data = {
    "Name" : ["raj","tisha","siya"],
    "Age" : [21,20,19],
    "Marks" : [75,69,70]
}
df = pd.DataFrame(data)
print(df)


# In[9]:


df = pd.read_csv("student.csv")
print(df)


# In[14]:


df.head()


# In[15]:


df.tail()


# In[16]:


df.shape


# In[17]:


df.describe()


# In[18]:


df.columns


# In[19]:


df.dtypes


# In[20]:


import pandas as pd

data = {
    "Name": ["Amit", "Rahul", "Priya", "Neha", "Jay"],
    "Age": [21, 22, 20, 23, 21],
    "Marks": [85, 90, 78, 88, 65],
    "City": ["Vadodara", "Ahmedabad", "Surat", "Vadodara", "Surat"]
}

df = pd.DataFrame(data)


# In[22]:


result = df[df["Marks"]>80]
print(result)


# In[23]:


result = df[df["City"]=="Vadodara"]
print(result)


# In[24]:


result = df[
    (df["Marks"]>80) &
    (df["Age"]>20)
    ]
print(result)


# In[25]:


result = df.sort_values(by="Marks")
print(result)


# In[26]:


result = df.sort_values(by="Marks",ascending=False)
print(result)


# In[28]:


result = df.sort_values(
    by=["City", "Age"],
    ascending=[True, False]
)
print(result)


# In[29]:


import pandas as pd

data = {
    "Name": ["Amit", "Rahul", "Priya", "Neha", "Jay"],
    "City": ["Vadodara", "Surat", "Vadodara", "Surat", "Vadodara"],
    "Marks": [85, 90, 78, 88, 65]
}

df = pd.DataFrame(data)


# In[30]:


result = df.groupby("City")["Marks"].mean()
print(result)


# In[31]:


result = df.groupby("City")["Marks"].sum()
print(result)


# In[32]:


result = df.groupby("City")["Name"].count()
print(result)


# In[36]:


result = df.groupby("City")["Marks"].agg(
    ["mean","max","min","count"]
    )
print(result)


# In[ ]:




