a=int(input("enter the value for a:"))#10
b=int(input("enter the value for b:"))#20
#assignment operators
a,b=10,20
print(a)#10
print(b)#20
a,b=b,a
print(a)#20
print(b)#10
a=b=c=100
print(a,b,c)#100 100 100
a+=200
print(a)#300
a-=100
print(a)#200