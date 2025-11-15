def add(P,Q):
    return P+Q
def sub(P,Q):
    return P-Q
def multiply(P,Q):
    return P*Q
def div(P,Q):
    return P/Q
print("Please choose the operation: ")
print("a) Addition")
print("b) Subtraction")
print("c) Multiplication")
print("d) Division")
c=input("Enter your choice (a/b/c/d): ")

n1=float(input("Enter the first number: "))
n2=float(input("Enter the second number: "))

if c=="a":
    print(n1, "+", n2 , "=", add(n1,n2))
elif c=="b":
    print(n1, "-", n2 , "=",sub(n1,n2))
elif c=="c":
    print(n1, "into", n2 , "=",multiply(n1,n2))
elif c=="d":
    print(n1, "divided by", n2 , "=",div(n1,n2))
else:
    print("INVALID INPUT")

