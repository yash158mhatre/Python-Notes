data=open("1testfile1.txt")
read=data.read()
if "RMF" in read:
    print("yes word RMF is present")
data.close()    