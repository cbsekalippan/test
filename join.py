x="apple is for health"
y=input(" enter the word: ")
x1=x.split()
lis=int(len(x1)//2)
string=x1[0:lis]+[y]+x1[lis:len(x1)]
string=' '.join(string)
print(string)
