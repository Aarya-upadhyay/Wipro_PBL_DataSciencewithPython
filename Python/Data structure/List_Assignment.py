"""
Q1 Write a program to create a list of 5 integers and display the list of items Access individual elements through index """
list1=[1,2,3,4,5]
for i in range(len(list1)):
    print(list1[i])

""" Q2 Write a program to append a new item to the end of the list"""
l2=[1,2,3,4,5]
l2.append(10)
print(l2)

""" Q3 Write a program to reverse the order of the items in the list"""
l3=[1,2,3,4,5]
l3=l3[::-1]
print(l3)

""" Q4 Write a program to print the number of occurences of a specified element in an existing list """
l4=[1,1,1,3,4,5]
print(l4.count(1))

"""
Q5 Write a program to append the items of list1 to list2 in the front
"""

l5=[1,2,3,4]
l=l5
l11=l5.copy()
print(l)
print(l11)

"""
Q6 write a program to insert a new iten before the second element in an existing list"""
l6=[1,2,3]
l6.insert(0,4)
print(l6)

"""
Q7 Write a program to remove the item from a sppecified index in a list"""
l6=[1,2,3]
l6.pop(0)
print(l6)

"""
Q8 WAP to remove the first occurance of specified element from the list"""
l7=[1,2,3,4,5,4]
l7.remove(4)
print(l7)
