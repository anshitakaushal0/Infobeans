#Time converter

print(" To convert event duration into Human readable format enter : ")
a= int( input (" Total duration ( In sec. ) : "))

h = a//3600
m = ( a % 3600 ) // 60
s = a % 60

print( " Hours : ", h, " Minutes : ", m, " Seconds : ",s )

