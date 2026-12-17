import re
# text="a aa aaa aaaa b ab abb"

# print(re.findall(r'a*',text)) #0 or more
# print(re.findall(r'a+',text)) #1 or more
# print(re.findall(r'a?',text)) # 0 or 1

# text="Python123 Java456 C++"

# print(re.findall(r'[A-Z]',text))
# print(re.findall(r'[0-9]',text))
# print(re.findall(r'[A-Za-z]+',text))

# text =" I like Python and Java"
# pattern=r"Python|Java|I"
# print(re.findall(pattern,text))

# text="2025-12-17"
# pattern=r"(\d{4})-(\d{2})-(\d{2})"
# result=re.search(pattern,text)
# if result:
#   print(result.group(0))
#   print(result.group(1))
#   print(result.group(2))
#   print(result.group(3))

# text="cat category scatter cat"
# print(re.findall(r'\bcat\b',text))

# text="<p>hello</p><p>world</p>"
# print(re.findall(r'<.*>',text))
# print(re.findall(r'<.*?>',text))

text="100 USD, 200 INR, 300 USD"
pattern=r""