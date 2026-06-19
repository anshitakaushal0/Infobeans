#Compound Interest calculator 

p = float ( input (" principal : "))
r = float ( input (" Rate :"))
t = float ( input (" Time :"))
a = p * (1 + r/100) ** t
ci = a - p 
a = round(a,2)
ci = round(ci,2)
print (" Amount = ",a)
print (" Compound intrest = ",ci)
