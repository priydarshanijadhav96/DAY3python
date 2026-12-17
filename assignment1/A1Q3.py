n=int(input("Enter four digit numbers:"))
a=n//1000
b=(n//100)%10
c=(n//10)%10
d=n%10
print(f"Face values={a},{b},{c},{d}")

print(f"place values={a*1000} {b*100} {c*10} {d}")


print(f"Reverse order of number:")
print(d*1000+c*100+b*10+a)