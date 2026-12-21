from sys import getsizeof

X = input("Enter value: ") # Entered value: "Rahul" (Showing below result for it)

print("Type of ",X, ":", type(X)) # Type of  Rahul : <class 'str'>
print("Memory Address: ", id(X)) # Memory Address:  2659876175088
print("Size: ", getsizeof(X), "bytes") # Size:  46 bytes