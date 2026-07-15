"""#Numpy
import numpy as np
arr=np.array([1,2,3,4,5])
print(arr)

#Dimensions in array.
ar=np.array(32)
print(type(ar))
ar1=np.array([1,2,3,4,5])
print(type(ar1))
ar2=np.array([[1,2,3],[4,5,6]])
print(ar2)
# 3d arrays.
ar3=np.array([[[1,2,3],[4,5,6]],[[1,2,3],[4,5,6]]])
print(ar3)
ar4=np.array([1,2,3],ndmin=5)
print(ar4)
print(ar1[2]+arr[1])
print(ar2[0,2])
#Array slicing.
print(ar1[1:])
print(ar2.dtype)

arr1=np.array([1.1,2.1,3.1])
newarr=arr1.astype("i")
print(newarr)
print(arr1)
arr2=np.array([1,0,3])
newar=arr2.astype(bool)
print(newar)
print(arr2)
arrr1=np.zeros(10)
print(arrr1)
arrr2=np.ones(10)
print(arrr2)
arrr3=np.arange(10)
print(arrr3)
arrr4=np.linspace(0,19,)
print(arrr4)

#Numpy copy and view.
import numpy as np
arr=np.array([1,2,3,4,5])
x=arr.copy()
y=arr.view()
print(x)
print(y)
print(x.base)
print(y.base)
#Shape of an array.
ar=np.array([[1,2,3],[4,5,6]])
print(ar.shape)
ar1=np.array([1,2,3,4,5],ndmin=5)
print(ar1)
print(ar1.shape)
#Reshaping the arrays.
ar2=np.array([1,2,3,4,5,6,7,8,9,10,11,12])
new=ar2.reshape(12,1)
print("The new array is:",new)
#1d to 3d
ar3=np.array([1,2,3,4,5,6,7,8,9,10,11,12])
newa=ar3.reshape(2,3,2)
print(newa)
ar4=np.array([1,2,3,4,5,6,7,8])
print(ar4.reshape(2,4).base)

ar5=np.array([[1,2,3],[4,5,6],[7,8,9],[10,11,12]])
print(ar5.shape)
ne=ar5.reshape(-1)
print(ne)
for i in ar5:
    print(i)

#Iterating through arrays using nditer:
arr1=np.array([[[1,2],[3,4]],[[5,6],[7,8]]])
for i in np.nditer(arr1):
    print(i)
a=np.array([[1,2,3,4],[5,6,7,8]])
for x in np.nditer(a[:,::2]):
    print(x)

#Enumerate
b=np.array([1,2,3])
for idx,x in np.ndenumerate(b):
    print(idx,x)
#2d
c=np.array([[1,2,3,4],[5,6,7,8]])
for idx,x in np.ndenumerate(c):
    print(idx,x)

#Project Mark analyzer.
import numpy as np
marks=np.array([[85,90,78],[70,88,92],[95,80,85],[60,75,70]])
print("Marks:\n",marks)
total=marks.sum(axis=1)
print("\nTotal Marks:\n",total)
#Print average
average=marks.mean(axis=1)
print("\nAverage Marks:\n",average)
#Highest marks
high=marks.max(axis=1)
print("The highest marks:",high.max())
low=marks.min(axis=1)
print("The lowest marks:",low.min())
topper=np.argmax(total)
print("\nTopper Student index:",topper)
#Joining the arrays.
import numpy as np
ar=np.array([1,2,3,4,5,6])
arr=np.array([8,9,7,6,5])
a=np.concatenate((ar,arr))
print(a)

ar1=np.array([1,2,3])
ar2=np.array([4,5,6])
ar=np.stack((ar1,ar2),axis=1)
print(ar)
arr=np.hstack((ar1,ar2))
print(arr)
arr=np.vstack((ar1,ar2))
print(arr)

#Array Splitting
x=np.array([1,2,3,4,5,6,1,2,3,4,5,6])
newar=np.array_split(arr,3)
print(newar[0])
print(newar[1])
print(newar[2])
#Array Searching.
y=np.where(x==2)
print(y)

z=np.searchsorted(ar1,2)
print(z)
z1=np.sort(x)
print(z1)

#Filtering the arrays.
m=np.array([31,32,33,34,35])
fil_ar=[]
for i in m:
    if i>42:
        fil_ar.append(True)
    else:
        fil_ar.append(False)
new=arr[fil_ar]
print(new)
print(fil_ar)
#Sales management project.
import matplotlib.pyplot as plt

import numpy as np
sales=np.array([[1000,1200,1500],
                [2000,1800,2200],
                [1700,1600,1900],
                [2500,2300,2700]])
plt.title("Sales Data")
plt.plot(sales)
plt.show()

print("The total sales:",sales.sum(axis=1))
print("Total monthly sale:",sales.sum(axis=0))
print("Max sale:",sales.max())
print("Average:",sales.mean())


#Generate random number
from numpy import random
x=random.randint(100)
print(x)
#Generate random float.
y=random.rand(70)
print(y)
#generating random array.
z=random.randint(100,size=(3,5))
print(z)
#generate random no. from array.
m=random.choice([2,3,4,7])
print(m)
#Probability Function.
#We can generate a random no using choice and random module.
n=random.choice([2,3,4,7],p=[0.2,0.3,0.5,0.0],size=(100))
print(n)
from numpy import random
import numpy as np
ar=np.array([1,2,3,4,5])
random.shuffle(ar)
print(ar)
a=np.array([5,4,3,2,1])
print(random.permutation(a))

import numpy as np
import matplotlib.pyplot as plt
xpoints=np.array([0,6])
ypoints=np.array([0,250])
plt.plot(xpoints,ypoints)
plt.show()

import numpy as np
import matplotlib.pyplot as plt
xpoints=np.array([1,5])
ypoints=np.array([2,4])
plt.plot(xpoints,ypoints,'o')
plt.show()


import numpy as np
import matplotlib.pyplot as plt
xpoints=np.array([1,2,6,8])
ypoints=np.array([3,8,1,10])
plt.plot(xpoints,ypoints)
plt.show()
import numpy as np
import matplotlib.pyplot as plt
x=np.arange(1,11)
y=x**2
plt.plot(x,y,'o')
plt.title("Square Function")
plt.show()

import numpy as np
import matplotlib.pyplot as plt
student=['Aman','Priya','Rahul','Anjali']
marks=np.array([85,92,78,88])
plt.bar(student,marks)
plt.title("Student Marks")
plt.xlabel("Student")
plt.ylabel("Marks")
plt.show()
import numpy as np
import matplotlib.pyplot as plt
xpoints=np.array([1,3,5,7,9])
ypoints=np.array([2,4,6,8,10])
plt.plot(xpoints,ypoints,marker='o',ms=20,mec='r',mfc='black')
plt.show()
import numpy as np
import matplotlib.pyplot as plt
xpoints=np.array([10,20,30,40,50])
ypoints=np.array([4,9,25,36,49])
plt.plot(xpoints,marker='o',linestyle='dashed',color='red',mec='b',mfc='white',lw=20.5)
plt.plot(ypoints)
plt.show()

#Labels and titles
import numpy as np
import matplotlib.pyplot as plt
x=np.array([80, 85, 90, 95, 100, 105, 110, 115, 120, 125])
y=np.array([240, 250, 260, 270, 280, 290, 300, 310, 320, 330])
plt.plot(x,y)
plt.title("Sports Watch Data")
plt.xlabel('Average Pulse')
plt.ylabel("Calorie Burnage")
plt.show()
#Set font properties for title and labels.
import numpy as np
import matplotlib.pyplot as plt
x=np.array([80,85,90,95,100,105,110,115,120,125])
y=np.array([240,250,260,270,280,290,310,320,330,340])
font1={'family':'serif','color':'blue','size':20}
font2={'family':'serif','color':'darkred','size':15}
plt.title('Sports Watch Data',fontdict=font1)
plt.xlabel('Average Pulse',fontdict=font2)
plt.ylabel('Calorie Burnage',fontdict=font2)
plt.grid(axis='x')
plt.subplot(2,1,2)
plt.plot(x,y)
plt.show()

import numpy as np
import matplotlib.pyplot as plt
#plot 1:
x=np.array([0,1,2,3])
y=np.array([3,8,1,10])
plt.plot(x,y)
plt.title("Sales")
#Plot 2
x=np.array([0,1,2,3])
y=np.array([10,20,30,40])

plt.subplot(1,2,2)
plt.plot(x,y)
plt.title("Income")
plt.suptitle("MY SHOP")
plt.show()


import numpy as np
import matplotlib.pyplot as plt
x = np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
y = np.array([99,86,87,88,111,86,103,87,94,78,77,85,86])
colors = np.array(["red","green","blue","yellow","pink","black","orange","purple","beige","brown","gray","cyan","magenta"])
plt.scatter(x,y,color=colors)

x=np.array([2,2,8,1,15,8,12,9,7,3,11,4,7,14,12])
y = np.array([100,105,84,105,90,99,90,95,94,100,79,112,91,80,85])
plt.scatter(x,y,color='black')
plt.show()

import matplotlib.pyplot as plt
import numpy as np
x=np.random.randint(100,size=(100))
y=np.random.randint(100,size=(100))
colors=np.random.randint(100,size=(100))
sizes=10*np.random.randint(100,size=(100))
plt.scatter(x,y,c=colors,s=sizes,alpha=0.5,cmap='Dark2')
plt.colorbar()
plt.show()

## Bar Graph
import numpy as np
import matplotlib.pyplot as plt
x=np.array(['A','B','C','D'])
y=np.array([3,8,1,10])
col=np.random.randint(100,size=(100))
plt.bar(x,y,width=0.1,color='Pink')
plt.barh(x,y,height=0.1)
plt.show()
import numpy as np
import matplotlib.pyplot as plt
days=np.arange(1,11)
prices=np.array([150,152,149,155,158,160,157,162,165,170])
plt.plot(days,prices,marker='o')
plt.plot(prices,color='red')
plt.grid()
plt.show()
#Creating Histogram.
import numpy as np
import matplotlib.pyplot as plt
x=np.random.normal(170,10,250)
plt.hist(x)
plt.show()
#Creating Pie Chart.
import numpy as np
import matplotlib.pyplot as plt
y=np.array([35,25,25,15])
z=np.array(['Apple','Banana','Kiwi','Peach'])
exp=np.array([0.1,0,0,0])
mycolor=np.array(['pink','black','blue','brown'])
plt.pie(y,labels=z,explode=exp,shadow=True,colors=mycolor)
plt.legend(title='Four Fruits')
plt.show()
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
x=np.array(['A','B','C','D','E','F'])
y=np.array([400,300,350,415,475,370])

#Create dataframe
df=pd.DataFrame({'Student':x,
                 "Marks":y})
grade=[]
df['Percentage']=df['Marks']/5

for i in df["Percentage"]:
    if i>=90:
        grade.append("A")
    elif i>=80:
        grade.append("B")
    elif i>=70:
        grade.append("C")
    elif i>=60:
        grade.append('D')
    else:
        grade.append("Fail")

df["Grade"]=grade

print(df)
print('\nTopper:')
print(df[df['Marks']==df['Marks'].max()])
print('\nAverage Marks:',df['Marks'].mean())
print('\nHighest Marks:',df['Marks'].max())
print('\nLowest Marks:',df['Marks'].min())

plt.figure(figsize=(8,5))
plt.bar(df['Student'],df['Marks'])
plt.title("Student Marks")
plt.xlabel("Student")
plt.ylabel("Marks")
plt.grid(axis='y')
plt.show()
#Sales Data Dashboard.
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
product=np.array(['Laptop','Mobile','Keyboard','Mouse','Monitor','Printer'])
sales=np.array([25,40,30,55,20,15])
price=np.array([55000,25000,1500,700,12000,9000])
df=pd.DataFrame({'Product':product,'Units Sold':sales,'Price':price})
df['revenue']=df['Units Sold']*df['Price']
print(df)
print("Total Revenue:",df['revenue'].sum())
print('Average Revenue:',df['revenue'].mean())

plt.figure(figsize=(10,5))
plt.bar(df['Product'],df['revenue'])
plt.title("Total Revenue")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.grid()
plt.show()
#Revenue Share
plt.figure(figsize=(7,7))

plt.pie(
    df["revenue"],
    labels=df["Product"],
    autopct="%1.1f%%",   # Show percentage
    startangle=90,       # Rotate chart
    shadow=True          # Add shadow
)

plt.title("Revenue Share")
plt.show()
print(df.head())
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
a=pd.read_excel('Students_Result_Analysis 3')
#Project Expense Tracker.........................../////////////////////////222@@@@@@@@@@@@@@@@@
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
df=pd.read_csv('Expense.csv',on_bad_lines='skip',header=1)
print(df.head())
print(df.columns)
print(df.tail())
print(df.describe())
df["Unnamed: 2"]=pd.to_numeric(df["Unnamed: 2"],errors='coerce')
print("Total Spent:",df["Unnamed: 2"].sum())
print("Average Expense:",df["Unnamed: 2"].mean())
print(df[df["Unnamed: 2"]==df['Unnamed: 2'].max()])
print(df[df["Unnamed: 2"]==df['Unnamed: 2'].min()])
category_expense=df.groupby('Unnamed: 3')['Unnamed: 2'].sum()
print(category_expense)
#Bar Graph.
plt.figure(figsize=(8,5))
plt.bar(category_expense.index,category_expense.values)
plt.title("Expense by Category")
plt.xlabel("Category")
plt.ylabel("Amount")
plt.grid(axis='y')
plt.show()
category_expense=category_expense[category_expense>0]
#Pie Chart
plt.figure(figsize=(7,7))
plt.pie(category_expense.values,labels=category_expense.index,autopct='%1.1f%%',shadow=True)
plt.title("Expense Distribution")
plt.show()
print(df.head())
#Daily Expense Trend.
plt.figure(figsize=(9,5))
plt.plot(df['Unnamed: 3'],df['Unnamed: 2'].values,marker='o')
plt.title("Daily Expense ")
plt.xlabel("Date")
plt.ylabel("Amount")
plt.grid(True)
plt.show()
#Weekly Expense
df.columns=['Name','Bank','Amount','Date','Status']
df=df[df["Date"]!='Date']
df['Date']=pd.to_datetime(df['Date'])
df['Amount']=pd.to_numeric(df['Amount'],errors='coerce')
print(df.head())
weekly=df.groupby(pd.Grouper(key='Date',freq='W'))['Amount'].sum()
plt.figure(figsize=(10,5))
plt.plot(weekly.index,weekly.values,marker='o')
plt.title("Weekly Expense")
plt.xlabel("Week")
plt.ylabel("Amount")
plt.grid(True)
plt.show()
#Histogram
plt.figure(figsize=(7,5))
plt.hist(df['Amount'],bins=5)
plt.title("Histogram of Amount")
plt.xlabel("Amount")
plt.ylabel("Frequency")
plt.show()
print("Total Expense :", df["Amount"].sum())
print("Average Expense :", df["Amount"].mean())
print("Maximum Expense :", df["Amount"].max())
print("Minimum Expense :", df["Amount"].min())
df.to_csv("Expense_Report.csv", index=False)
#Sales Dashboard@@@@@@@@@@@@@@@@@@>>>>>>>>>>>>>>>>>>>>>
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import numpy as np
import matplotlib.pyplot as plt
df=pd.read_excel("Salesmax.xlsx")
print(df)
print(df.columns)
print(df.head())
print(df.tail())
print(df.describe())
print(df.info())
print('No')
print(df.isnull().sum())
print(df['Discount %'].mean())
print(df['Discount %'].median())
#Finding the duplicates
print("Duplicate Rows:", df.duplicated().sum())
print(df)
#Date and Units Sold.
product=df.groupby("Date")["Units Sold"].sum()
print(product)
print(product.max())
#Which city have max sale of which product.
Pro=df.groupby(['Product','City'])['Units Sold'].sum()
print(Pro)
df['Revenue']=df['Units Sold']*df['Price']
df['Discount Amount']=df['Revenue']*df['Discount %']/100
df['Final Revenue']=df['Revenue']-df['Discount Amount']
print("+++++++++Sales Dashboard +++++++++")
print("Total Orders:",len(df))
print("Total Revenue:",df['Revenue'].sum())
print("Average Revenue:",df["Revenue"].mean())
print("Highest Revenue:",df['Revenue'].max())
print("Lowest Revenue:",df['Revenue'].min())
#Best Selling Product

best=df.groupby("Product")['Units Sold'].sum()
print(best.sort_values(ascending=False))
#Revenue BY Product.
rev=df.groupby('Product')['Revenue'].sum()
print(rev.sort_values(ascending=False))
#Revenue By City
profit=df.groupby('City')['Revenue'].sum()
print(profit.sort_values(ascending=False))
#Category wise revenue
cate=df.groupby('Category')['Revenue'].sum()
print(cate.sort_values(ascending=False))
#Sales Person Performance
sales=df.groupby('Salesperson')['Revenue'].sum()
print(sales.sort_values(ascending=False))
#Top 10 customers.

customer=df.groupby('Customer ID')['Revenue'].sum()
print(customer.sort_values(ascending=False).head(10))
#Discount Analysis.
discount=df.groupby('Product')['Discount %'].mean()
print("Average Discount:", discount.mean())
#Machine Learning.
x=df[['Units Sold','Price']]
y=df['Revenue']
X_train,X_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)
model=LinearRegression()
model.fit(X_train,y_train)
prediction=model.predict(X_test)
print(prediction[:5])"""

#>>>>>>>>>>>>>>>>>>  Data Quality Report <<<<<<<<<<<<<<<<<<
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_excel("Large.xlsx")
print(df)
print(df.columns)
print(df.head())
print(df.info())
print(df.isnull().sum())
print(df.describe())
print(df.duplicated().dropna())
print(df.duplicated().sum())
#Calculate missing value percentage.
missing=df.isnull().sum()
mis_per=(missing/len(df))*100
report=pd.DataFrame({"Column":df.columns,
                     "Missing Count":missing.values,
                     "Missing Percentage":mis_per.values,})
print(report)

#Perform Duplicate Detection.
print("Total Duplicate Rows:",df.duplicated().sum())
dup=df[df.duplicated()]
print(dup)


dupli=df.duplicated().sum()
unique=len(df)-dupli
plt.figure(figsize=(4,4))
plt.pie([dupli,unique],
        labels=['Dupli','Unique'],
        autopct='%1.1f%%',
        shadow=True, )
plt.title("Duplicate Records")
plt.show()
