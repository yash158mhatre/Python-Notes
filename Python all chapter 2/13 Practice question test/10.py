n = [1, 2, 2, 3, 4, 4, 4, 5]

for i in n[:]:  # Using a copy of the list
    if n.count(i) > 1:
        n.remove(i)  # Modifying original list

print(n)  
