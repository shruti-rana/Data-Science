#!/usr/bin/env python
# coding: utf-8

# In[3]:


import matplotlib.pyplot as plt
x = [1,2,3,4,5]
y = [10,20,30,40,50]
plt.plot(x,y)
plt.show()


# In[4]:


months = ["jan","feb","mar","apr","may"]
sales = [10000,4000,5000,12000,20000]

plt.plot(months,sales)
plt.title("Monthly sales report")
plt.xlabel("months")
plt.ylabel("sales")
plt.show()


# In[5]:


plt.plot(
    months,
    sales,
    color="blue",
    marker="o",
    linestyle="--",
    linewidth=2,
    markersize=8
)

plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.grid(True)

plt.show()


# In[6]:


students = ["a","b","c","d","e"]
marks = [55,45,69,75,85]

plt.bar(students,marks)
plt.title("Students marks")
plt.xlabel("students")
plt.ylabel("marks")
plt.show()


# In[8]:


plt.barh(students,marks)
plt.title("Students marks")
plt.xlabel("marks")
plt.ylabel("students")
plt.show()


# In[9]:


hours = [1,2,3,4,5,6]
marks = [55,65,78,75,88,85]
plt.scatter(hours,marks)

plt.title("Study hours vs Marks")
plt.xlabel("study hours")
plt.ylabel("marks")
plt.show()


# In[13]:


marks = [45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 90, 95]
plt.hist(marks,bins=7,edgecolor="blue")
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Number of students")
plt.show()


# In[17]:


activities = ["present","absent","leave"]
values = [85,10,5]
plt.pie(
    values,
    labels = activities,
    autopct="%1.1f%%"
)
plt.title("Student Attedence")
plt.show()

plt.pie(
    values,
    labels=activities,
    autopct="%1.1f%%",
    startangle=90,
    explode=(0.1, 0, 0),
    shadow=True
)

plt.show()


# In[18]:


marks = [40, 45, 50, 55, 60, 65, 70, 75, 80, 150]
plt.boxplot(marks)
plt.title("Student Marks Box Plot")
plt.ylabel("marks")
plt.show()


# In[20]:


students = ["a","b","c","d"]
marks = [78,85,80,93]
hours = [5,3,4,6]

plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
plt.bar(students,marks)
plt.title("student marks")

plt.subplot(1,2,2)
plt.plot(students,hours,marker="o")
plt.title("study hours")

plt.tight_layout()
plt.show()


# In[2]:


import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]

y1 = [10, 20, 30, 40, 50]
y2 = [15, 25, 35, 45, 55]

plt.plot(x, y1, label="2025", marker="o")
plt.plot(x, y2, label="2026", marker="s")

plt.title("Yearly Comparison")
plt.xlabel("Months")
plt.ylabel("Sales")

plt.legend()
plt.grid(True)

plt.show()


# In[3]:


import numpy as np

x = np.array([1,2,3,4,5])
y = np.array([10,20,30,40,50])

plt.plot(x,y)

plt.title("Numpy and Matplotlib")
plt.show()


# In[4]:


x = np.linspace(0, 10, 100)
y = x ** 2

plt.plot(x, y)

plt.title("Square Function")
plt.xlabel("X")
plt.ylabel("X Square")

plt.show()


# In[5]:


import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Student" : ["A","B","C","D"],
    "Marks" : [68,45,78,85]
}

df = pd.DataFrame(data)

plt.bar(df["Student"],df["Marks"])

plt.title("Student Performance")
plt.xlabel("Student")
plt.ylabel("Marks")

plt.show()


# In[ ]:




