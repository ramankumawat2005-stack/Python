# function => function ek code of block hota hai jesa hum baar-baar call karka use karte hain.
# function ke andar hum code ko organize kar sakte hain aur usko baar-baar use kar sakte hain.
# function ko define karne ke liye hum def keyword ka use karte hain.
# function ke andar hum parameters pass kar sakte hain aur return statement ka use karke value return kar sakte hain.
# function ke andar hum docstring ka use karke function ke baare mein information de sakte hain.    
# function ke andar hum default parameters ka use kar sakte hain jisse agar hum function ko call karte hain aur parameters pass nahi karte hain to default value use hoti hai.
# function ke andar hum variable length arguments ka use kar sakte hain jisse hum function ko call karte hain aur jitne bhi parameters pass karna chahte hain wo pass kar sakte hain.

# syntax:
# def function_name(parameters):
#     """docstring"""
#     # code block
#     return value

# example:
def add(a, b):
    """This function adds two numbers."""
    return a + b
result = add(5, 10)
print(result)  # Output: 15



# example 2:
def greet(name="Guest"):
    """This function greets the person with the given name."""
    return f"Hello, {name}!"
print(greet())  # Output: Hello, Guest!
print(greet("Alice"))  # Output: Hello, Alice!



# example 3:
def multiply(*args):
    """This function multiplies all the given numbers."""
    result = 1
    for num in args:
        result *= num
    return result




print(multiply(2, 3, 4))  # Output: 24
print(multiply(5, 6))  # Output: 30




# example 4:
def factorial(n):
    """This function returns the factorial of a number."""
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
    
print(factorial(5))  # Output: 120
print(factorial(0))  # Output: 1





# example 5:
def is_prime(n):
    """This function checks if a number is prime or not."""
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
print(is_prime(7))  # Output: True
print(is_prime(10))  # Output: False