#Mobile EMI calculation 


print(" Want to know your EMI ? ")
print(" Please enter :")

mp = float( input (" Mobile price : "))
dp = float( input (" Down payment : "))
ir = float( input (" Interest rate : "))
m = float( input (" Months : "))

ra = mp - dp
ti = ra + ( ra/100*10)
emi = ti / m

print (" Remaining Amount : ",ra,"/-")
print (" Total with Interest : ",ti,"/-")
print (" Monthly EMI : ",emi,"/-")
