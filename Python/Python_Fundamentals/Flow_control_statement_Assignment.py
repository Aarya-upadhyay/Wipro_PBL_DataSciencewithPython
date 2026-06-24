# Q1 Write a Program to check if given number is positive negative or zero
def check_num(n):
    if n>0:
        print(f"{n} is positive number")
    elif n<0:
        print(f"{n} is negative number")
    else:
        print("Zero")
n=int(input("enter the number"))
check_num(n)

# Q2 Write a program to check if given number is even or odd
def check_even(n):
    if n%2==0:
        print(f"{n} is an even number")
    else:
        print(f"{n} is an odd number")
n=int(input("Enter the number"))
check_even(n)

# Q3 Given two non negative values, print true if they have the same last digit such as with 27 and 57 
# (7,17)->True | (8,81)->False

def check_last_digit(n1,n2):
    return (n1%10)==(n2%10)
n1=int(input("enter first number"))
n2=int(input("enter second number"))
a=check_last_digit(n1,n2)
print(a)


# Q4 Write a program to print numbers 1 to 10 in a single row with one tab space
def show_num(n):
    for i in range(1,n+1):
        print(i,end="   ")
show_num(10)


# Q5 Write a program to print even numbers between 23 and 57 . Each number should be printed in new row
def print_num(x,y):
    for i in range(x,y+1):
        if i%2==0:
            print(i)
print_num(23,57)

#Q6 Write a program to check if given number is prime or not
def is_prime(n):
    if n<2:
        return False
    for i in range(2,n):
        if n%i==0:
            return False
    return True
n=int(input("Enter the num"))
a=is_prime(n)
print(a)


#Q7 Write a program to print prime number between 10 and 99
def Print_primes(x,y):
    for i in range(x,y):
        c=0
        for j in range(1,i+1):
            if i%j==0:
                c+=1
        if c==2:
            print(i)
Print_primes(10,99)
        
         

#Q8 Write a program to print the sum of all the digits in a num (123)-> 6
def num_sum(n):
    s=0
    while n:
        d=n%10
        s+=d
        n//=10
    print(s)
num_sum(124)

#Q9 Write a program to reverse a given number and print (123)->(321)
def rev(n):
    rev=0
    while n:
        d=n%10
        rev=rev*10+d
        n=n//10
    print(rev)
rev(123)


# Q10 Write a program to find if a no is palindrome or not
def is_palindrome(n):
    a=n
    rev=0
    while n:
        d=n%10
        rev=rev*10+d
        n=n//10
    return rev==a
a=is_palindrome(12321)
print(a)



