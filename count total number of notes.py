#COUNT NO. OF NOTES IN THE AMOUNT
amount = int(input("Enter amount:"))
note=int(input("Enter which note you want(100 or 200 or 500 )"))


notes1 = amount//note #Using floor divison
print("NOTES ARE:",notes1)

remaining_notes1 = amount//note #using floor divison
print("The remaining RS:",remaining_notes1)
