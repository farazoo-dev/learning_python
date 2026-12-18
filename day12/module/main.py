import  math_operation
a = int(input("enter first number:"))
b = int(input("enter second number:"))

sum = math_operation.add(a,b)
sub = math_operation.sub(a,b)
mul = math_operation.mul(a,b)
div = math_operation.div(a,b)

print("sum:", sum)
print("sub:", sub)
print("mul:", mul)
print("div:", div)
