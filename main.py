import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv('data.csv')
#print(df.head())
#print(df.columns.to_list())
#print(df.info())
#data cleaning
df=df.drop_duplicates()
#numerical data cleaning

df.columns=df.columns.str.strip().str.lower().str.replace(' ','_')
df['price']=df['price'].str.replace(',','').astype(float)

df['rate_per_sqft']=df['rate_per_sqft'].str.replace(',','').astype(float)
#print(df['price'])

#print(df['rate_per_sqft'])
#print(df.columns.to_list())

#categorical data cleaning
#df['status']=df['status'].str.strip().str.lower()
#print(df['status'])
#df['rera_approval']=df['rera_approval'].str.strip().str.lower().map({'approved': True,'not approved by rera': False})
#print(df['rera_approval'])
#print(df.info())

#Question 1: which is the costliest flat in the dataset?
costliest_flat=df.loc[df['price'].idxmax()]
print("the costliest flat in the dataset is: ")
print(costliest_flat)

#question 2: which locality has the highest average price?
highest_ag_price=df.groupby('locality')['price'].mean().idxmax()
print("the locality with the highest average price is: ")
print(highest_ag_price)
print(df.groupby('locality')['price'].mean().sort_values(ascending=False).head(20))

#question 3which locality has the highest price per sqft?
highest_rate_per_sqft=df.groupby('locality')['rate_per_sqft'].mean().idxmax()
print("the locality with the highest price per sqft is: ")
print(highest_rate_per_sqft)   

#question 4: do reay to move properites cost more than under construction properties?
avg_price_ready_to_move=df[df['status']=='ready to move']['price'].mean()   
avg_price_under_construction=df[df['status']=='under construction']['price'].mean()
if avg_price_ready_to_move > avg_price_under_construction:
    print("ready to move properties cost more than under construction properties")
else:   
    print("under construction properties cost more than ready to move properties")

#question 5: do rera approved properties cost more than non rera approved properties?
avg_rera_approved_price=df[df['rera_approval']==True]['price'].mean()
avg_non_rera_approved_price=df[df['rera_approval']==False]['price'].mean()
if avg_rera_approved_price > avg_non_rera_approved_price:       
    print("rera approved properties cost more than non rera approved properties")       
else:    print("rera approved properties do not command a price premium")       

