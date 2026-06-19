#Travel Distance Calculation

print(" To calculate the distance enter : ")
s = float ( input (" Enter Speed : ")) 
h,m = input (" Enter time :").split()
print(h)
print(m)

tt = h + m/60
d = s * tt
print(" Total time :", tt)
print(" Distance :", d)