'''
Regular Expressions ---> A Regular Expression (RegEx) is a sequence of characters that
defines a search pattern.it is used to search,find,match,extract,validate and replace text efficiently..

Python provides a built-in module -->re -->web development,Data Validation,Data Cleaning and Text Processing..
'''
#\w --> Any word character (letters,underscore,digits) -->[a-zA-Z0-9]
#\d --> Any digit [0-9]
#\W --> Any non word character(spaces,symbols) --> [^a-zA-Z0-9]
#\D --> Any non digit -->[^0-9]
#\s --> Any whitespace characters -->[\t\n\r]
import re
'''
text = "Order ID: 4563"
result = re.search(r'\d+',text)
print(result)
print(result.start()) #returns the index of the start of the substring 
print(result.group()) #returns the grouped object
print(result.end()) #returns the indx of end of the substring

a = "\n"
print(a)
print(len(a))
b = r"\n" #A raw string tells python to treat backslashes (\) also as a character
print(b)
print(len(b)) #Python treats \ and n as two characters.. 
'''

#Regular Expression functions -->re.match(),re.search(),re.findall(),
#re.fullmatch(),re.sub(),re.split()...

#re.match() -->checks whether the pattern matches only at the beggining of the string...
#if the beggining matches -->it returns a match object
'''
#result = "Hello world"
result = "hi guys"
g = re.match(r"hi",result)
print(g)
if g:
    print("Match is found")
else:
    print("No Match")



#re.search()--> searches the entire string and returns only the first occuurance of the pattern

text = "Codegnan is of 9 years old and has 3 branches with 15 centers"
result = re.search(r"\d+",text)
#print(result)
#print(result.group())
#re.findall() --> returns all matching patterns as a list
h = re.findall(r"\d+",text)
#print(h)
#print(*h)

subjects = "Python 3 Java 21 c++ 23 HTML 5 CSS 3"
#from above case get all tech stack names
#stack = re.findall(r'\w+',subjects)
stack = re.findall(r'[A-Za-z]+',subjects)
print(stack)
versions = re.findall(r'[0-9]+',subjects)
print(versions)
'''

#re.finditer(),re.sub(),re.compile(),re.split()

#re.finditer() --> returns an iterator of match objects.Each match object contains
#info such as -->matched text,starting index,ending index

#we will use it when we need both matched value and its position

text = "Python 45 Aptitude 60 FastAPI 45"
result = re.finditer(r"[A-Za-z]+",text)
print(result)
#print(*result)
for i in result:
    print(i.group(),i.start(),i.end())

#you have text as below get only special characters from it
text = "Python@123#"
h = re.findall(r"\w+",text)
print(h)
k = re.findall(r"^\w+",text)
print(k)
l = re.findall(r"\W+",text) #it returns symbols as \W -->matches it
print(l)


#res.sub() --> It will substitute the given matched pattern
#replaces the matched text --> replaces all the occurances

text = "Ilove cat and the cat is in the room,the cat is sleeping."
result = re.sub(r"cat","dog",text)
print(result)
g = re.sub(r"\s","$",text)#whereever we have space it will be replaced
print(g)
text = "Python 45days Codegnan9 years"
j = re.sub(r'\d+',"**",text)
print(j)
j = re.sub(r'\d',"**",text)
print(j)
k = re.sub(r'\w', '*', text)
print(k)
k = re.sub(r'\D', '*', text)
print(k)
k = re.sub(r'\W', '*', text)
print(k)

#re.fullmatch() ---> checks whether the entire string matches the given patterns
#---> mainly used in data validations such as Email Validation,Mobile Number,
#PAN Validation,Aadhar Validations

result = re.fullmatch(r'\d{10}',"8106429771")
print(result)
print(result.group())
#Mobile number validation  ---> Most start wit 6,7,8 or 9
#Must contain only 10 digits
mobile = input("Enter the Mobile Number : ")
if re.fullmatch(r"^[6-9]\d{9}",mobile):
    print("Valid Mobile number")
    with open("data.txt","w") as f:
        f.write(mobile)
else:
    print("Invalid Mobile number")

#Email ID Validation --->
#^ ----> beginning of the string
#[A-Za-z0-9._%+-]+----->username
#@-----> Mandatory Symbol
#[A-Za-z0-9.-]+Domain names
#\. --->Dot
#[A-Za-z]{2,} ----> Domain name extensions (.com,.in,.org etc.,)
#$---->End of the String

email = input("Enter the Email ID: ")
if re.fullmatch(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$", email):
    print("Valid Email ID")
    with open("data.txt", "w") as f:
        f.write(email)
else:
    print("Invalid Email ID")
'''
#re.split(),re.compile()
#re.split() ---> splits a string whenever the given pattern matches
text="apple,banana;orange,grapes:kiwi"
result = re.split(r"[,:;]",text)
print(result)

#re.compile() ---> when the same pattern is used many times in a program

text="python 30 aptitude 20 sql 20 softskills 15 problemsolving 15"
pattern = re.compile(r"[A-Za-z]+")
print(pattern)
for i in pattern.findall(text):
    print(i)
for i in pattern.finditer(text):
    print(i.group(),i.start(),i.end())

#Tasks:
#PAN VAlidation ---> Validate the input as PAN Number
#Aadhar Validation ---> Must contain 12 digits
#User name Validation ---> only alphabets,digits,underscore,no spaces,no symbol

'''





    
