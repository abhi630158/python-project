print("ABHISHEK RAJALA")
# This is a single-line comment
"""
This is a multi-line comment (actually a multi-line string).
It can span multiple lines.
Used for detailed explanations or documentation.
"""
num =10
price= 99.9
is_active= True
name= "Abhishek"
grade='a'
print("Integer:", num)
print("Float:", price)
print("Boolean:", is_active)
print("Character:", grade)
print("String:", name)
value = 100
def show_scope():
     value = 50
     print("Inside function (Local value):", value)
show_scope()
print("Outside function (Global value):", value)