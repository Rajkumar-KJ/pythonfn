def introduce(name, age):
    print(f"My name is {name}, and I am {age} years old.")

introduce(age=25, name="Bob")


square = lambda x: x**2
print(square(5))  


def calculate(a, b):
    return a+b, a-b, a*b

add_res, sub_res, mul_res = calculate(10, 5)
print(add_res, sub_res, mul_res)



def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)

print(factorial(5))  



