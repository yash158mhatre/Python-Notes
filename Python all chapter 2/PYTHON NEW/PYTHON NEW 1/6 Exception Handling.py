# code1
a=[1,2,3,4]
try:
   print(a[5]) 
except Exception as e :
    print(e)    
# code2
try:
    for i in range(1,5):
        b=a[i]
except Exception as e:
    print(e)
# code3
try:
    n=int("ok")
except Exception as e:
    print(e)

# this is show error