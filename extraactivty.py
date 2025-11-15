def sp(p):
    p=4*p
    print("The perimeter is " , p)

def rp(l,b):
    p1=2*(l+b)
    print("The perimeter is " , p1)

def cp(r):
    c=2*(3.14)*r
    print("The circumference is " , c)

print("Choose the shape whose perimeter you wish to find: ")
print("a) Square")
print("b) Rectangle")
print("c) Circle")
choice=input("Enter your choice (a/b/c): ")
if choice == "a":
    p=float(input("Enter the side length: "))
    sp(p)

elif choice=="b":
    l=float(input("Enter the length: "))
    b=float(input("Enter the breadth: "))
    rp(l,b)
elif choice=="c":
    r=float(input("Enter the radius: "))
    cp(r)
