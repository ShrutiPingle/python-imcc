import re
# text="a aa aaa aaaa b ab abb"

# print(re.findall(r'a*',text)) #0 or more
# print(re.findall(r'a+',text)) #1 or more
# print(re.findall(r'a?',text)) # 0 or 1

# text="Python123 Java456 C++"

# print(re.findall(r'[A-Z]',text))
# print(re.findall(r'[0-9]',text))
# print(re.findall(r'[A-Za-z]+',text))

text =" I like Python and Java"
pattern=r"Python|Java|I"
print(re.findall(pattern,text))