sub1=float(input("Enter subject marks:"))
sub2=float(input("Enter subject marks:"))
sub3=float(input("Enter subject marks:"))

total=sub1+sub2+sub3
per=total/3

print("percentage=",per)

if(per>=90):
   print(grade="A")
elif(per>=80):
   print(grade="B")
elif(per>=70):
   print(grade="C")
elif(per>=60):
   print(grade="D")
elif(per>=50):
   print(grade="E")
elif(per<=40):
   print(grade="F")
