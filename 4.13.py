import re
text = " my email is student@kanchiuniv.ac.in and phone is 9908153027"
print("text:",text)
m=re.match(r"my",text)
print("match('my'):",m.group() if m else None)
s=re.search(r"\d {10}", text)
print("search phone :", s.groiup () if s else None )
emails = re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9,-]+\.[A-Za-z]{2,}",text)
digits=re.findall(r"\d+",text)
print("findall emails:",emails)
print("findall digits :",digits)
masked=re.sub(r"\d{10}","xxxxxxxxxx",text)
print("After sub:",masked)
reg = input("enter register (e.g. CSE2025001):")
if  re.fullmatch(r"[A-Z]{3}\d{7}",reg):
    print("valid register formate ")
else:
    print("inavalid register format")
