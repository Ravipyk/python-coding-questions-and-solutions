'''
Write a python program to check given string is a palindrome or not.

Example:
LIRIL -> Palindrome
RAJAN -> Not a palindrome
'''
def palindromeFun(n):
    if(len(n)==1):
        print("Single digit is a palindrome, not further processing required")
        return True
    if(len(n)==0):
        print("Empty String is also considered as palindrome, However Please pass some value to compute a palindrome")
        return False
    lengthOfInpout=len(n)%2
    var=-1
    for i in range(0,lengthOfInpout+1):
        print("i={} and n[i]={}",i,n[i])
        if(n[i]==n[var]):
            print(n[i], n[var])
            var=var-1
            continue
        else:
            print("Not a palindrome")
            return False
    return True

if(palindromeFun(n)):
    print("The given string is a palindrome")
else:
    print("The given string is not a palindrome")