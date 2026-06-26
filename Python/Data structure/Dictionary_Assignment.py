"""
Q1 WAP to add a key and value to a dictionary"""
d1={0:10,1:20}
d1[2]=30
print(d1)

"""
Q2 WAP to concatenate following to new one
"""
d2={3:20,4:24}
d3={5:90,6:10}
d={**d1,**d2,**d3}
print(d)

"""Q3 WAP to check if a given key already exists in a dictionary"""

if 1 in d1:
    print("True")
else:
    print("False")

"""
Q4 WAP to iterate over a dictionary using for loop and print the keys alone values alone and both key and value"""
# Sample dictionary
my_dict = {'apple': 3, 'banana': 5, 'cherry': 2}

# 1. Print keys alone
print("--- Keys Alone ---")
for key in my_dict:
    print(key)

# 2. Print values alone
print("\n--- Values Alone ---")
for value in my_dict.values():
    print(value)

# 3. Print both key and value
print("\n--- Both Key and Value ---")
for key, value in my_dict.items():
    print(f"Key: {key}, Value: {value}")

"""
Q5 WAP to prepare a dictionary where the keys are numbers between 1 and 15  inclusive and the value are the square of the keys"""
dict={}
for i in range(1,16):
    dict[i]=i*i
print(dict)

"""Q6 WAP to sum all the values in a dictionary , considering the values will be of int type"""
s=0
for i in dict:
    s+=dict[i]
print(s)