import math

x = float(input("Enter first side: "))
y = float(input("Enter second side: "))

if x > 0 and y > 0:
    hyp = math.sqrt(x ** 2 + y ** 2)
    print("Third side (hypotenuse) =", hyp)
else:
    print("Sides must be positive.")
