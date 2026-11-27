
while True:
 print("Menu for printing patterns")
 print("--------------------------------------")
 print("1.Print a Square.")
 print("2.Print a Right-Angle Triangle.")
 print("3.Print a Diamond.")
 print("4.Exit Programme.")
 print("--------------------------------------")

 c=int(input("Enter your choice (1-4):"))


 if c==1:
    n=int(input("Enter the height of the square:"))
    for i in range(1,n+1):
        print(f"* "*n)
 elif c==2:
    n=int(input("Enter the height of the right-angle triangle:"))
    for i in range(1,n+1):
        print(f"*"*i)
 elif c==3:
    n=int(input("Enter the height of the diamond:"))
    for i in range(1,n+1):
        print(f" "*(n-i)+"*"*(2*i-1))
    for i in range(n,0,-1):
        print(f" "*(n-i)+"*"*(2*i-1))
 elif c==4:
    print("Exit programme")
    print("Thank you!")
    break
 else:
    print("Invalid choice. Please enter a number between 1 and 4.")

  
  
        


    

