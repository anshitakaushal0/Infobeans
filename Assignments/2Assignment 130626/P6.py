#Smart coin machine 

print( "Enter amount to know possible coins of 10s  & 5s " )
a = int ( input (" Amount : "))
t = a // 10
f = ( a % 10 ) // 5

print( " Your coins will be " )
print( "10s -> 10 *" ,t, " = " , ( 10*t ) )
print( " 5s -> 5 *" ,f, " = " , ( 5*f ) )
print( " Total amount = ",a )
