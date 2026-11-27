n=int(input("Enter the number of electrical resistors connected:"))
print("You are connected in series or parallel:")
print("S-Series")
print("P-Parallel")
c=input("Enter S or P:")

r=list(map(int,input("Enter the values of the resistors separated by commas:").split(",")))

if c.upper()=="S":
   res=sum(r)
   print(f"The single equivalent resistance is {res}")
elif c.upper()=="P":
    res=1/sum(1/i for i in r) 
    print(f"The single equivalent resistance is {res:.2f}")
else:
    print("Enter invalid value")
