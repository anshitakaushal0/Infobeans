#Student Marks Analysis

print(" To calculate Total marks, Average, and percentage of 5 subjects enter : ")
e = float ( input (" English : "))
h = float ( input (" Hindi : "))
m = float ( input (" Maths : "))
p = float ( input (" Physic : "))
c = float ( input (" Chemistry : "))

t = e+h+m+p+c
a = t/5
p = t/500*100

print(" Total :",t)
print(" Average :",a)
print(" Percentage :",p)

