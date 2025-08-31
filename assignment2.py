print("input numbers:")
x= float(input("enter 1st: "))
y= float(input("enter 2nd: "))
print("type 1 for addition")
print("type 2 for subtraction")
print("type 3 for multiplication")
print("type 4 for division")
print("type 5 for power")
print("type 6 for floor division")
print("type 7 for modulos")

c=int(input("enter choice: "))
if c==1:
  out=x+y
  op="+"
elif c==2:
    out=x-y
    op="-"
elif c==3:
    out=x*y
    op="*"
elif c==4:
   out=x/y
   op="/"
elif c==5:
   out=x**y
   op="^"
elif c==6:
   out=x//y
   op="//"
elif c==7:
   out=x%y
   op="%"
print("{} {} {} = {}".format(x,op,y,out))




