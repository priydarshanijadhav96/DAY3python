a=int(input("Enter number of calls:"))
if a<100:
    bill=200
elif a<150:
    bill=200+(a-100)*0.60
elif a<200:
    bill=200+(50*0.60)+(a-150)*0.50
else:
    bill=200+(50*0.60)+(50*0.50)+(a-200)*0.40
print(f"bill={bill}")