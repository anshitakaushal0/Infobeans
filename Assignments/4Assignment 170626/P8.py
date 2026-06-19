#Compound interest :
#A person invests money in a bank that provides compound interest annually.


print ( " To calculate compound intrest enter :")
p = float (input (" Principal : "))
r = float (input (" Rate :"))
t = float (input (" Time :"))

a = p * (1 + r / 100)**t
print(" Amount after interest : ",a)
