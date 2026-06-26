"""Q1 wap to count the number of upper and lower case letters in a string"""
s="Aarya Upadhyay"
uc=0
lc=0
for i in s:
    if i.isupper():
        uc+=1
    elif i.islower():
        lc+=1
print(uc,lc)


"""Q2 Wap to check if given string is palindrome or not"""
s1="Aarya"
s1.lower()
l=0
r=len(s1)-1
while l<r:
    if s1[l]!=s1[r]:
        print("not palindrome")
        break
    l+=1
    r-=1
if l==r:
    print("palindrome")


"""Q3 given a string return a new string made of n copies of the first 2 chars of the original string where n is the length of the string the string len will be >=2 if input is "wipro" then op should be "WiWiWiWiWi" """
text="wipro"
first_two = text[:2]
n = len(text)
result = first_two * n    
print(result)

""" Q4 given a string if the first or last char is 'x' , return the string without those 'x' char else return thwe string uunchanged if the input is "xHix" then op is "hi" """
text = "xHix"

if len(text) > 0:
    if text[-1] == 'x':
        text = text[:-1]

if len(text) > 0:
    if text[0] == 'x':
        text = text[1:]
print(text)

""" Q5 given return a string made of n repetitions of the last n char of the string you may assume that n is between 0 and thhe length of the string inclusive for example if the inputs are Wipro and 3 then the op should be propropro"""
text = "Wipro"
n = 3
last_n_chars = text[-n:] if n > 0 else ""
result = last_n_chars * n
print(result)
