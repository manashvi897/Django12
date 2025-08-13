
    


#write a function sum_number(n) that use loop to calculate sum of numbers from 1 to n
'''
def sum_number(n):
    sum=0
    for i in range(1,n+1):
         sum = sum + i

    print(sum)

sum_number(15)

    '''

# write a function to count the vowels that comes in the word
'''
def count_vowel(word) :
    vowels= "AEIOUaeio"
    count=0
    for i in word:
       if i in vowels:
          count=count+1

    print(count)

count_vowel("apple")
'''


#write a function to reverse the string

'''def reverse_string(s):
    rev_string = ""
    for i in s:
       rev_string= i + rev_string

       print(rev_string)

reverse_string("python")'''


def fact(num):
    fact=1
    for i in range(1,num+1):
        fact=fact*i

    print(fact)

fact(9)    

    
    
   
#longest word 

def unique_elements(lst):
    unique_list = []
    for item in lst:
        if item not in unique_list:  # check if already added
            unique_list.append(item)
    return unique_list

# Example usage:
data = [1, 2, 2, 3, 4, 1, 5]
print(unique_elements(data))
