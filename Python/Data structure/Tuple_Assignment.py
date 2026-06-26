"""Q1 WAp to print 4th element from the first and 4th from the last of the tuple"""
t1=(1,2,3,4,5,6)
print(t1[3],t1[-4])

""" Q2 Wap to check whether an element exist in a tuple or not"""
if 7 in t1:
    print("True")
else:
    print("not exist")

""" Q3 WAP to covert a list to a tuple"""

l=list(t1)
print(l)
t1=tuple(l)

""" Q4 WAP to find index of an element in a tuple"""
print(t1.index(4))

""" Q5 Wap to replace last value in a list to 100"""
t = [(10, 20, 30), (40, 50, 60), (70, 80, 90)]

# Replace the entire last tuple
t[-1] = (t[-1][0], t[-1][1], 100)

print(t)
