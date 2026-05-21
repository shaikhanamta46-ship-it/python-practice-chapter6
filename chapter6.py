#functions in python are a block of statements which perform a specific task and return a value.
#function syntax
#def_function_name(parameters):
#some work 
#return value

#its a function used to calculate the avg of three numbers


from itertools import count


def avg(a, b, c):
    sum = a + b + c
    return sum / 3
print(avg(98, 95, 56))


#itsa functions to check if number is even or odd
 
def cal_even_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"
print(cal_even_odd(24))

#its a program thats shows the sum of 2 numbers

def sum(a,b):
    return a + b
print(sum(45,45))

#practice question1
cities = ["Jaipur","New York","rishikesh","Darjeeling","Hong kong"]
heroes = ["SRK","Salman khan","Shahid kapoor","Utkarsh sharmna"]

def print_len(list):
    print(len(list))

print_len(cities)
print_len(heroes)

#practice question2

def print_list(list):
    for el in list:
        print(el, end=" ")
print_list(cities)

#practice question3

def calc_fact(n):
    fact = 1
    for i in range(1,n+1):
        fact *= i 
        print(fact)
calc_fact(9)

#practice question 4
def converter(usd_val):
    inr_val = usd_val * 94.91
    print(usd_val,"USD=",inr_val,"INR")
converter(100) 

#lets make a randoom function which generates a random number between 1 to 100

def print_random():
    import random
    rand_num = random.randint(1,100)
    print(rand_num)

#lets make a new function
# to find the largest number among three numbers
def max(a,b,c):
    if(a >= b and a >= c):
        return a 
    elif(b >= c):
        return b
    else:
        return c
print(max(45,56,45))

#lets make a function to reverse string
def reverse_string(str):
    rev_str =""
    for i in range(len(str)-1,-1,-1):
         rev_str += str[i] 
    return rev_str

        
print(reverse_string("shaikh anam"))

#wap to check palindrome string or number

def is_palindrome(str):
    rev_str = reverse_string(str)
    if str == rev_str:
        return "Palindrome"
    else:
        return "Not a palindrome"

print(is_palindrome("maanam"))

#function to count vowels in a string
def count_vowels(str):
    count = 0 
    for char in str:
        if char in "aeiouAEIOU":
           count += 1
    return count
print(count_vowels("anamtashaiokh")) 

#use recursion and calculate teh sum of digits of a number
def sum_of_digits(n):
    if n == 0:
        return 0 
    else:
        return(n % 10) + sum_of_digits(n // 10)
print(sum_of_digits(12345))

