#Change return system 

print ( " To calculate 100/- , 50/- , 10/- notes enter : " )
a = int ( input ( " Amount : " ))
hr = a % 100
h = a//100
fr = hr % 50
f = a//50
tr = fr % 10 
t = a//10
print( h )
print( f )
print ( t )