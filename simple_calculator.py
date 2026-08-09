print("Simple Calculator")
while True:
   n=int(input("Enter:\n1-Addition\n2-Substraction\n3-Multiplication\n4-Division\n5-TO exit:"))
   if n==1:
      a=float(input("Enter the first number:"))
      b=float(input("Enter the second number:"))
      print("Answer is:",a+b)
   elif n==2:
      a=float(input("Enter the first number:"))
      b=float(input("Enter the second number:"))
      print("Answer is:",a-b)
   elif n==3:
      a=float(input("Enter the first number:"))
      b=float(input("Enter the second number:"))
      print("Answer is:",a*b)  
   elif n==4:
      a=float(input("Enter the first number:"))
      b=float(input("Enter the second number:"))
      print("Answer is:",a/b)
   elif n==5:
      break
   else:
      print("YOU HAVE ENTERED WRONG CHOICE!!")
    