Basic_Salary=float(input("Enter basic salary: "))

if(Basic_Salary<=10000):
   HRA=(Basic_Salary*100)/20
   DA=(Basic_Salary*100)/80
   print("\n Gross Salary: ",Basic_Salary+HRA+DA)
elif(Basic_Salary<=20000):
   HRA=(Basic_Salary*100)/25
   DA=(Basic_Salary*100)/90
   print("\n Gross Salary: ",Basic_Salary+HRA+DA)
elif(Basic_Salary>20000):
   HRA=(Basic_Salary*100)/30
   DA=(Basic_Salary*100)/95
   print("\n Gross Salary: ",Basic_Salary+HRA+DA)
else:
    print("\n Please enter valid basic salary")
