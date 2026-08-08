import random
print("Try to guess the number which the computer have!!")

comp_num=random.randint(1,100)
attp=0
while True:
   num=int(input("Enter the number between 1 to 100:"))
   if(comp_num==num):
     print("Got it right!!")
     print("Number of attemps=",attp)
     break
   elif(comp_num>num):
      print("Wrong!! too small")
      attp+=1
   else:
      print("Wrong!! too large")
      attp+=1
