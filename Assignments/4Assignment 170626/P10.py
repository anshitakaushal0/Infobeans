#Time conversion :
#Convert total seconds into hours, minutes, and seconds.


ts = int ( input (" Total second :"))

hours = ts // 3600
remaining_sec = ts % 3600
minutes = remaining_sec // 60
seconds = remaining_sec % 60

print (" Hours :",hours)

print (" Minutes :",minutes)

print (" Seconds :",seconds)


