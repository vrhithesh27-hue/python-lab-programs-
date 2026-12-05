book={"title":"python basics","author":"gudio","year":2024,"pages":320}
print("dictionary:",book)
key=input("enetr key to search:")
if key in book :
    print(f"key '{key}' exits. value=", book[key])
else:
    print(f" key '{key}' does not exist.")
val=book.get(key)
print("using get():","found->", val if val is not None else "not fount")







          
