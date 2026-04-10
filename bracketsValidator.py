'''
Write a python program which will verify whether the given brakcets are balanced or not.

example:
(())[] -> valid and balanced

{{}{ -> not a valid one

'''


def bracketsValidator(bracketsInput):
    mapping = {')':'(','}':'{',']':'['}
    stack = []
    for index in range(0,len(bracketsInput)):
        if bracketsInput[index] in list(mapping.values()):
            stack.append(bracketsInput[index])
        elif bracketsInput[index] in list(mapping.keys()):
            if mapping[bracketsInput[index]] == stack[-1]:
                stack.pop()
        else:
            print("Invalid bracket stream")
            return False
    if(len(stack)==0):
        return True
    else:
        return False

userInp = input("Input your brackets: ")
#if(bracketsValidator("({([)[})")):
if (bracketsValidator(userInp)):
    print("Brackets are valid and balanced")
else:
    print("Invalid backets")