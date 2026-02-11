# Que 1 homework
a=int(input("Enter any number to convert: "))
b=bin(a)
c=oct(a)
d=hex(a)
print("Binary value of a number is:",b)
print("Octal value of number is:",c)
print("Hexadecimal value of number is:",d)

# Que 2 homework
e=input("Enter any value to convert it to decimal:")
i=e[0:2]
if i=="0x":
    f=int(e,2)
    print("value is:",f)
if i=="0o":
    g=int(e,8)
    print("Value is:",g)
else:
    h=int(e,16)
    print("Value is:",h)
