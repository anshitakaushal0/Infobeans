#Salary breakdown

print(" Want to breakdown your salary , enter :")
ms = float( input (" Monthly salary :"))
wd = int( input (" Working days :"))
wh = float( input (" Working hours per day :"))

d = ms/wd
h = d/wh

print(" Salary per day: ",d)
print(" Salary per hour: ",h)