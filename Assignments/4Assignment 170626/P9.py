#Petrol cost calculator 
#You traveled a certain distance. Based on mileage and petrol price, calculate fuel used and total cost.


print (" To calculate cost of petrol enter :\n")
d = float ( input ( " Distance :"))
m = float ( input ( " Mileage :"))
pp = float ( input ( " petrol price :"))

pu = d/m
tc = pu * pp

print ( "\n Petrol used :",pu )
print ( " Total cost :",tc )
 