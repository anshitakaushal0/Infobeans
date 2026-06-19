#Restaurant bill split 

print(" Want to split the bill between friends ? ")
print(" Please enter :")

t = float( input (" Total bill amount : "))
g = float( input (" GST : "))
sc = float( input (" Service charge : "))
n = float( input (" Number of friends : "))

fb = t + ( t/100*5) + ( t/100*10)
s = fb/n

print(" Final bill :", fb )
print(" Each person will pay :", s)