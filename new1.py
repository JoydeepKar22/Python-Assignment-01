import logging

logging


def consonants(s: string) -> integer:
    '''
    This function takes a string as input and return the number of consonants present in the string.
    Parameter:
        s : string
    Output:
        count : integer
    '''
    count = 0
    for i in s:
        if s not in "aeiouAEIOU":
            count  += 1
    logging.info()
    return count

s = 'joydeep'
a = consonants(s)
print("the number of consonants present in s is: ")
print(a)

