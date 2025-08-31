import re
# pattern=r'\d+'
# text="there are 123 apples and 456 bananas"

# #to find the first match
# match=re.search(pattern,text)
# if match:
#    print("match found: " ,match.group())


# #find all matches 
# matches=re.findall(pattern,text)
# if match:
#    print("all matches found: ",matches)


# #to replce 
# rep_now=re.sub(pattern,input("enter word  "),text)
# print("modified text: ",rep_now)

# a="1234-2345-3456 is my aadhar and my bro's is 1234-1234-1234"
# aadhar_no=r'(\d{4})-(\d{4})-(\d{4})'
# group1=re.search(aadhar_no,a)
# if group1:
#     w=group1.group()
#     first_group=group1.group(1)
#     second_group=group1.group(2)

#     print(w)
#     # print(first_group)
#     print(second_group)


 
#  #find all matches 
# adms=re.findall(aadhar_no,a)
# if adms:
#    print("all matches found: ",adms)

#mail extraction 
email="CEO email elvineldhose@gmail.com and billionare email chinappan@gmail.com"
extract= r'\b[\w\.-]+@[\w\.-]+\.\w+\b'
mail=re.findall(extract,email)
print("mail address found: ",mail)
