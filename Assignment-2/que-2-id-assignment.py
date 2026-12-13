from sys import getsizeof
a=[10]
b=[10]
x=10
y=10

print(id(a))
print(id(b))

print(id(x)==id(y))
print(getsizeof(x))
