#!/usr/bin/env python
# coding: utf-8

# In[3]:


import numpy as np
marks = [50, 60,70,80,90]
mean = np.mean(marks)
print("Mean:", mean)


# In[8]:


import numpy as np
marks = [50, 60,65,75,85,90]
median = np.median(marks)
print("Median:", median)


# In[10]:


from scipy import stats
marks = [50,60,60,70,80,60,90]
mode = stats.mode(marks, keepdims=False)
print("Mode:", mode.mode)


# In[11]:


import numpy as np
from scipy import stats

marks = [45, 50, 60, 60, 70, 80, 90]

print("Mean:", np.mean(marks))
print("Median:", np.median(marks))
print("Mode:", stats.mode(marks, keepdims=False).mode)


# In[13]:


import numpy as np
marks = [10,20,30,40]
variance = np.var(marks)
print("Variance:", variance)


# In[14]:


import numpy as np
marks = [10,20,30,40,50]
std = np.std(marks)
print("Standard Deviation:", std)


# In[15]:


import pandas as pd

data = {
    "Study_Hours": [1, 2, 3, 4, 5],
    "Marks": [30, 40, 50, 70, 90]
}

df = pd.DataFrame(data)

correlation = df["Study_Hours"].corr(df["Marks"])

print("Correlation:", correlation)


# In[16]:


import pandas as pd

data = {
    "Study_Hours": [1, 2, 3, 4, 5],
    "Marks": [30, 40, 50, 70, 90]
}

df = pd.DataFrame(data)

print(df.cov())


# In[17]:


favourable = 1
total = 2

probability = favourable / total

print("Probability:", probability)


# In[18]:


dice = [1, 2, 3, 4, 5, 6]

favourable = 3  
total = len(dice)

print(favourable / total)


# In[19]:


import pandas as pd

data = [50, 55, 60, 65, 70, 75, 200]

Q1 = pd.Series(data).quantile(0.25)
Q3 = pd.Series(data).quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = [
    x for x in data
    if x < lower or x > upper
]

print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Outliers:", outliers)


# In[ ]:




