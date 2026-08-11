month=input("Enter month name:")

if(month=="febuary"):
    print("28 or 29 days in a month")
elif(month in ["april","june","september","octomber","november"]):
    print("30 days in a month")
elif(month in ["january","march","may","july","december","augest"]):
    print("31 days in a month")
