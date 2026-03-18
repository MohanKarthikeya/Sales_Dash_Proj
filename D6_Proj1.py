import matplotlib.pyplot as plt

plt.subplot(2,2,1)
month=['jan','feb','mar','apr','may','jun']
sale_a=[200,250,300,280,350,400]
sale_b=[180,220,260,300,330,370]
plt.plot(month,sale_a,linestyle=':',color='red',label='Sales A',marker='o')
plt.plot(month,sale_b,color='black',label='Sales B',marker='*')
plt.xlabel("Months")
plt.ylabel("Sales")
plt.title("Monthly Sales")
plt.grid()
plt.legend()

plt.subplot(2,2,2)
ad_spend=[10,20,30,40,50,60]
sales=[100,150,200,260,300,360]
plt.scatter(ad_spend,sales,marker='*',color='black',label='ad v sales')
plt.xlabel("AD Spend")
plt.ylabel("Sales")
plt.title("Relation between sales and ad spend")
plt.grid()
plt.legend(loc='upper left')

plt.subplot(2,2,3)
catagories=['Electronics','clothing','Food','Furniture']
revenue=[500,300,400,350]
plt.bar(catagories,revenue,color='blue')
plt.xlabel("Catagories")
plt.ylabel("Revenue")
plt.title("Product catogary distribution")
plt.grid(axis='y')
plt.legend()

plt.subplot(2,2,4)
reg=['North','South','East','West']
reg_sales=[30,25,20,25]
plt.pie(reg_sales,labels=reg,autopct='%1.1f%%',explode=(0.05,0,0,0))
plt.title("Regional Distribution")

plt.suptitle("Sales Performance Dashboard")
plt.tight_layout()
plt.show()