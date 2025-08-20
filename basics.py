# print("Hello this is python", end='\t')
# print("Welcome")

# print("apple","banana","kiwi",sep="/")

# num1 = "10"
# num2=20
# num2=50
# print(num2)
a,b,c= 20,30,40

# temp=a
# a=b
# b=c
# c=temp
c,a,b = a,b,c
print(a,b,c)

def add(*args):
    total = 0
    for x in args:
        total +=x
        print(total)
add(10,20)
add(10,20,30)