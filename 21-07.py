#Bit wise operator
#Logical operator

n1=35
print(n1>35)and(n1<35)
print(True and True)
print(False and True)

#Data conversions
num1=10
print(bool(num1))
num1=0
print(bool(num1))

num1=["fh",[],(),[1,2],False,5.5,2+3j]
print(bool(num1[0]))

num1=0+0j
print(bool(num1))
#or
print(2 or 0)
print(0 or 2)
print(True or 0)
print(5 or [1,2,3,])
    #and 
print(2 and 0)
print(0 and 2)
print(True and 0)
print(5 and [1,2,3,])
#not
print(not(True and True and True and False))
print(not(True or True or True or False))
#Bitwise operator
print(13&9)
print(9^11)

