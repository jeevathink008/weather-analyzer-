import numpy as np
data=np.array([])

n=int(input("enter number of data:"))

for i in range (n):
    print("enter ",i+1,"data:")
    a=float(input())
    data= np.append(data,a)

mean= np.mean(data)
max=np.max(data)
min=np.min(data)
range = max-min

diffrent=np.diff(data)
norm= data==35
hots= data > 35
colds= data < 35
a_avg=data>mean
b_avg=data<mean
var=np.var(data)

print ("avrage        :",mean)
print ("maximum       :",max)
print ("minimum       :",min)
print ("range         :",range)
print ("different     :",diffrent)
print ("normal days   :",data[norm].size)
print ("hottest days  :",data[hots].size)
print ("coldest days  :",data[colds].size)
print ("variation     :",var)


