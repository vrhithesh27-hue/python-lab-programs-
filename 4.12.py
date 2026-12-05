def is_anagram(s1,s2):
    a=sorted(s1.replace(" ","").lower())
    b=sorted(s2.replace(" ","").lower())
    return a==b
s1=input("enter first string :")
s2=input("enter second string :")
print("anadrams?", yes if is_anagram(s1,s2) else "no")
text=input("\n enter main string :")
sub =input("enter substring :")
if sub in text :
    print( f"subsrting '{sub}' is PRESENT at index ",text.find(sub))
else:
    print(f"subsrting '{sub}' is NOT PRESENT ")
