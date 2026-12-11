#!/usr/bin/env python
# coding: utf-8

# In[5]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# In[6]:


data = {
    "Month" : [1,2,3,4,5],
    "Sales": [100,150,130,200,250]
}
df = pd.DataFrame(data)

sns.lineplot(data=df, x="Month", y="Sales")

plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()


# In[7]:


# Dataset             Description

# tips            Restaurant bills and tips

# iris            Flower measurements

# titanic         Passenger information

# penguins        Penguin measurements

# flights         Monthly airline passengers

# diamonds        Diamond prices and features

# planets         Exoplanet discoveries

# mpg             Automobile fuel efficiency


# In[8]:


df = sns.load_dataset("tips")
print(df.head())


# In[9]:


print(df.head())       
print(df.tail())       
print(df.shape)        
print(df.columns)     
print(df.info())      
print(df.describe())   
print(df.isnull().sum())  


# In[10]:


df = sns.load_dataset("tips")

sns.scatterplot(
    data=df,
    x="total_bill",
    y="tip"
)
plt.title("Total Bill vs Tip")
plt.show()


# In[11]:


sns.scatterplot(
    data=df,
    x="total_bill",
    y="tip",
    hue="sex"
)
plt.title("Total Bill vs Tip")
plt.show()


# In[12]:


flights = sns.load_dataset("flights")

sns.lineplot(
    data=flights,
    x="year",
    y="passengers"
)

plt.title("Yearly Passenger Trend")
plt.show()


# In[13]:


sns.histplot(
    data=df,
    x="total_bill",
    bins=20,
    color="skyblue",
    kde=True
)

plt.title("Distribution of Total Bills")
plt.show()


# In[14]:


sns.kdeplot(
    data=df,
    x="total_bill",
    fill=True
)

plt.title("KDE Distribution")
plt.show()


# In[15]:


sns.ecdfplot(
    data=df,
    x="total_bill"
)

plt.title("ECDF Plot")
plt.show()


# In[16]:


sns.barplot(
    data=df,
    x="day",
    y="total_bill"
)

plt.title("Average Bill by Day")
plt.show()


# In[17]:


sns.countplot(
    data=df,
    x="day"
)

plt.title("Number of Customers by Day")
plt.show()


# In[18]:


sns.boxplot(
    data=df,
    x="day",
    y="total_bill"
)

plt.title("Bill Distribution by Day")
plt.show()


# In[19]:


sns.violinplot(
    data=df,
    x="day",
    y="total_bill"
)
plt.title("Violin plot of bills")
plt.show()


# In[20]:


sns.stripplot(
    data=df,
    x="day",
    y="total_bill",
    jitter=True
)

plt.title("Individual bills by day")
plt.show()


# In[21]:


sns.swarmplot(
    data=df,
    x="day",
    y="total_bill",
)

plt.title("Swarm plot")
plt.show()


# In[22]:


import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("iris")

corr = df.select_dtypes(include="number").corr()

sns.heatmap(
    corr,
    annot=True,
    cmap="coolwarm",
    linewidths=0.5
)

plt.title("Correlation Heatmap")
plt.show()


# In[23]:


df = sns.load_dataset("iris")

sns.pairplot(
    df,
    hue="species"
)
plt.show()


# In[24]:


sns.jointplot(
    data=df,
    x="sepal_length",
    y="petal_length",
    kind="scatter"
)
plt.show()


# In[25]:


df = sns.load_dataset("tips")

sns.regplot(
    data=df,
    x="total_bill",
    y="tip"
)
plt.title("Regression Analysis")
plt.show()


# In[26]:


sns.lmplot(
    data=df,
    x="total_bill",
    y="tip",
    hue="sex"
)
plt.show()


# In[27]:


# Style             Appearance

# darkgrid        Dark grid background

# whitegrid       White background with grid

# dark            Dark background

# white           Plain white background

# ticks           White background with axis ticks


# In[28]:


sns.set_theme(style="ticks")
sns.histplot(data=df,x="total_bill",kde=True)
plt.show()


# In[29]:


# sns.set_palette("deep")
# sns.set_palette("pastel")
# sns.set_palette("muted")
# sns.set_palette("bright")
# sns.set_palette("colorblind")
# sns.set_palette("viridis")


# In[30]:


sns.boxplot(
    data=df,
    x="day",
    y="total_bill",
    palette="viridis",
    hue="day",
    legend=False
)

plt.show()


# In[31]:


plt.figure(figsize=(10, 5))

sns.scatterplot(
    data=df,
    x="total_bill",
    y="tip"
)
plt.xticks(rotation=90)
plt.show()


# In[32]:


df = sns.load_dataset("tips")
g = sns.FacetGrid(df,col="time")
g.map_dataframe(
    sns.histplot,
    x="total_bill"
)
plt.show()


# In[33]:


sns.relplot(
    data=df,
    x="total_bill",
    y="tip",
    hue="sex",
    col="time",
    kind="scatter"
)
plt.show()


# In[34]:


sns.displot(
    data=df,
    x="total_bill",
    hue="sex",
    kind="hist",
    kde=True
)
plt.show()


# In[35]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# In[36]:


df = sns.load_dataset("tips")


# In[37]:


print(df.head())
print(df.shape)
print(df.info())
print(df.describe())
print(df.isnull().sum())


# In[38]:


sns.heatmap(
    df.isnull(),
    cbar=False,
    cmap="viridis"
)
plt.title("Missing Values")
plt.show()


# In[39]:


sns.histplot(
    data=df,
    x="total_bill",
    kde=True
)
plt.title("Total Bill Distribution")
plt.show()


# In[40]:


sns.barplot(
    data=df,
    x="sex",
    y="tip"
)

plt.title("Average Tips by Gender")
plt.show()


# In[41]:


sns.boxplot(
    data=df,
    x="day",
    y="total_bill"
)

plt.title("Bills by Day")
plt.show()


# In[42]:


numeric_df = df.select_dtypes(include="number")

sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap="coolwarm"
)

plt.title("Feature Correlation")
plt.show()


# In[43]:


sns.pairplot(
    df,
    hue="sex"
)

plt.show()


# In[ ]:




