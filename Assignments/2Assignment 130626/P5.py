#Shopping tax calculator

print(" Know your shopping cart GST applied by just entering : ")
a = float ( input ( " Amount : " ) )
t = (a*12//100) 
f = t + a
 
print( " Tax : ",t, "/-" )
print( " Total amount with GST : ",f, "/-" )

