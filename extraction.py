import re 
class extract_data: 
 def __init__(self,emailno):
    self.emailno=emailno
 def extract(self):
    pattern=r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    num_pat=r"\d{10}"
    mail=re.findall(pattern,self.emailno)
    no=re.findall(num_pat,self.emailno)
    if len(mail):
        print(f"email  extracted:  ",mail)
    else:
        print("not able to extract")
    if len(no):
        print(f" number extracted:  ",no)
    else:
        print("not able to extract")
 def replace(self,new_word,old_word):
    rep=re.sub(rf"\b{old_word}\b",new_word,self.emailno)
    return rep
    
   

def main():
    data=input("enter the data:  ")
    old=input("\nenter the old wrod:  ")
    new=input("\nenter the new word:  ")
    obj=extract_data(data)
    obj.extract()
    catch=obj.replace(new,old)
    print(f"word after replacement is {catch}")
if __name__ == "__main__":
   main()