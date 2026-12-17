a=int(input("Enter marks of subject1:"))
b=int(input("Enter marks of subject2:"))
c=int(input("Enter marks of subject3:"))
avg=(a+b+c)/3
print(f"avg of marks={avg}")
if avg>=90:
    print("grade A")
elif avg>=80:
    print("grade B")
elif avg>=70:
    print("grade C")
elif avg>=60:
    print("grade D")
else :
    print("grade F")
