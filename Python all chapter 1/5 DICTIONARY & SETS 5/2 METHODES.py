marks={"ram":90,
       "ganesh":95,
       "yash":85,
       "akshya":80,
       "raj":[75,84,76]
}
print(marks.items(),"\n")
# it gives data in form of touples

print(marks.keys(),"\n")
# it gives key "left side data"

print(marks.values(),"\n")
# it gives value "Right side data"

marks.update({"raj":[84,76,74],"krishna":89})
print(marks,"\n")
# we can edit and update it

print(marks.get("ganesh"),"\n")

marks.pop("raj")
print(marks,"\n")
# use to remove any particular data the data 

marks.popitem()
print(marks,"\n")
# use to remove the last data pair in dictionary
