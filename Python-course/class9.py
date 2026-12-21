#activity 1

x = int(input("enter what num u want to find"))
sum = 0
for i in range(1, x+1):
    sum = sum+i
print("sum =", sum)



#activity 2

string = input("please enter ur own string")
string2 = ('')
for i in string:
   string2 = i + string2
print("the original string = ", string)
print("the reversed string = ", string2)



# activity 3

n = int(input("enter the value for n:"))
for i in range(n,0,-1):
    print(i)