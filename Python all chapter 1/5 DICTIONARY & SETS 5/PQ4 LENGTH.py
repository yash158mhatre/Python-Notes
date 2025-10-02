# check 80 & 80.00 are equal or not
s=set()
s.add(80)
# 80 & 80.00 are same and 
# set do not hold repeaded value
# compiler checks value not data type in this case
s.add(80.00)
s.add("80")
s.add("Eighty")
print(len(s))
print(s)