import math

def math_demo(n1, n2):
    print(f"Pi: {math.pi}")
    print(f"n1= {n1}, n2= {n2}")
    print(f"Square (sqr): {n1**2}")
    print(f"Square Root (sqr root): {math.sqrt(n1)}")
    print(f"Cube: {n1**3}")
    print(f"Cube Root: {math.cbrt(n1)}")
    a, b = int(n1), int(n2)
    print(f"Factorial of {a}: {math.factorial(a)}")
    print(f"GCD: {math.gcd(a, b)}")
    print(f"HCF: {math.gcd(a, b)}")
    print(f"LCM: {math.lcm(a, b)}")
math_demo(n1=5, n2=10)