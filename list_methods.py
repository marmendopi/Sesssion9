a = [1, 2, 3]
a.append(7)
print(a)
a.append("BOb")
print(a)
a[1] = "Alice"
print(a)
# extend is same as append but adda another list
a.extend(["James", "Bond"])
print(a)

# pop removes an item from position
a.pop(4) #Bob goes out
print(a)

#remove, removes by value
a.remove("Bond")
print(a)
