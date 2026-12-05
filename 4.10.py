employee={"id":101,"name":"hithesh","dept":"cse"}
print("original:",employee)
key=input(" enter new key :")
value=input("enter value :")
if key in employee:
    print("key already exists . updatingvalue.......")
employee[key]=value
print("after update ():",employee)
employee.update({"campus":"enathur"})
print("after update ():",employee)
employee.setdefault("university","scsvmv")
print("after setdefault():", employee)
