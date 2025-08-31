import math
def prime_number(n):
    if n<=1:
       return False
    if n==2:
        return True
    if n%2==0:
        return False
    for i in range (3,int(math.sqrt(n))):
        if i%n==0:
           return False
    else:
        return True
        

