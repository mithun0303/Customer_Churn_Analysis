#!/usr/bin/env python
# coding: utf-8

# In[2]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv("cc.csv.csv")
df.head(100)


# Replacing blank with 0 wherever there is 0 and no total charges can be recorded,

# In[3]:


df["TotalCharges"]=df["TotalCharges"].replace(" ","0")
df["TotalCharges"]=df["TotalCharges"].astype(float)
df.info()
df.describe()


# In[5]:


df["customerID"].duplicated().sum()
print(df["customerID"].duplicated().sum())


# In[8]:


def conv(value):
    if value==1:
        print("yes")
    else:
        print("no")
df["SeniorCitizen"]=df["SeniorCitizen"].apply(conv)


# In[23]:


ax=sns.countplot(x="Churn", data=df)
ax.bar_label(ax.containers[0])
plt.title("CustomerChurn")
plt.show()


# In[26]:


plt.figure(figsize = (3,4))
gb = df.groupby("Churn").agg({'Churn':"count"})
plt.pie(gb['Churn'], labels = gb.index, autopct = "%1.2f%%")
plt.title("Percentage of Churned Customeres", fontsize=10)
plt.show()


# From the above pie chart we have inferred that 26.54% of our existing customers have churned(left) our telco services such as mobile services, phone services, internet services, device protection, tech support, screening movies etc.

# In[27]:


plt.figure(figsize = (3,3))
sns.countplot(x = "gender", data = df, hue = "Churn")
plt.title("Churn by Gender")
plt.show()

