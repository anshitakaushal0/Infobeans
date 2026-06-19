#Simple interest calculator 

print( " To calculate simple interest on your savings enter: ")
p=  float ( input (" Principal amount : "))
r=  float ( input (" Rate of interest : "))
t=  float ( input (" Time ( In Years ) : "))
si= ( p*r*t ) / 100
print( " Your simple interest of amount ", p , " is : ")
print( si )