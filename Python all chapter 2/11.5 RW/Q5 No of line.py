data=open("Q5A No of line.txt")
for i in range(1,10):
    ok=data.readline()
    if "python" in ok:
        print(i)
data.close()