n=int(input("Enter the last three digits of your student registration number:"))

str_n=str(n)
num_digits=len(str_n)
sum=0
temp_num=n
while temp_num>0:
    digits=temp_num%10
    sum+=digits
    temp_num//=10
print(f"Sum of the digits:{sum}")

n1=1
total=0
for i in range(1,sum+1):
    total+=n1
    x=n1
    n1=total
    total=x
print(f"The Fibonacci number at position {sum} is:{total}")



      
