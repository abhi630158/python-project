for i in range(10):
    print("Bright IT CAREER")

i=1
while i<=20:
    print(i)
    i += 1

a,b =10,20
print(f"is {a} =={b}? {a==b}")
print(f"is {a}!={b}? {a !=b}")

i=1
for i in range (100):
    if(i%2 == 0):
     print("even numbers",i)
    else:
     print("odd",i)  

a,b,c =10,25,15
print("largest is :",max(a,b,c))

i =11
while i<20:
    if i%2 == 0:
      print(i)
    i+= 1   

i=1
while i<=10:
   print(i)
   i+=1
print(11)


num =2
is_prime =all(num % i !=0 for i in range(2,int(num**0.5)+1)) if num > 1 else false
print(f"{num}is prime " if is_prime else "not prime")
   
text="mad"
print("palindrome" if text  == text[::-1] else "not palindrome")