# opertor => + - * / % ** // < > <= >= == !=
# logical operator => and or not
# bitwise operator => & | ^ ~ << >>
# assignment operator => = += -= *= /= %= **= //= &= |= ^= >>= <<=
# identity operator => is is not
# membership operator => in not in
# Arthmetic operator => + - * / % ** //
# comparison operator => < > <= >= == !=

# operatores defecton => python ma operators asa symbol hote hai jo mathematical ya logical operations perform karte hain. Operators ke alag-alag types hote hain, jaise arthmetic operators, logical operators, bitwise operators, assignment operators, identity operators, aur membership operators. Har operator ka apna specific function hota hai, aur aap unhe apne code me use karke different operations perform kar sakte hain.

# logical operator => logical operators ka use karke aap multiple conditions ko combine kar sakte hain. Logical operators me 'and', 'or', aur 'not' shamil hote hain. 'and' operator tab true hota hai jab dono conditions true ho, 'or' operator tab true hota hai jab kam se kam ek condition true ho, aur 'not' operator kisi condition ko invert kar deta hai.

# bitwise operator => bitwise operators ka use karke aap integers ke bits par operations perform kar sakte hain. Bitwise operators me '&' (AND), '|' (OR), '^' (XOR), '~' (NOT), '<<' (left shift), aur '>>' (right shift) shamil hote hain. Ye operators binary representation me numbers ke bits ko manipulate karte hain.

# assignment operator => assignment operators ka use karke aap variables ko values assign kar sakte hain. Assignment operators me '=' (simple assignment), '+=', '-=', '*=', '/=', '%=', '**=', '//=' shamil hote hain. Ye operators variable ki current value ko update karne ke liye use hote hain.

# identity operator => identity operators ka use karke aap check kar sakte hain ki do variables same object ko refer karte hain ya nahi. Identity operators me 'is' aur 'is not' shamil hote hain. 'is' operator tab true hota hai jab dono variables same object ko refer karte hain, aur 'is not' operator tab true hota hai jab dono variables different objects ko refer karte hain.


# membership operator => membership operators ka use karke aap check kar sakte hain ki koi value kisi sequence (jaise list, tuple, string) me exist karti hai ya nahi. Membership operators me 'in' aur 'not in' shamil hote hain. 'in' operator tab true hota hai jab value sequence me exist karti hai, aur 'not in' operator tab true hota hai jab value sequence me exist nahi karti hai.


# Arthmetic operator => arthmetic operators ka use karke aap mathematical operations perform kar sakte hain. Arthmetic operators me '+' (addition), '-' (subtraction), '*' (multiplication), '/' (division), '%' (modulus), '**' (exponentiation), aur '//' (floor division) shamil hote hain. Ye operators numbers ke upar basic mathematical operations perform karte hain.


# comparison operator => comparison operators ka use karke aap values ko compare kar sakte hain. Comparison operators me '<', '>', '<=', '>=', '==' aur '!=' shamil hote hain. Ye operators values ke beech ki relationship ko determine karte hain.



# example1:
a = 10
b = 5
print(a + b)  # Addition
print(a - b)  # Subtraction
print(a * b)  # Multiplication
print(a / b)  # Division
print(a % b)  # Modulus
print(a ** b) # Exponentiation
print(a // b) # Floor Division
print(a > b)  # Greater than
print(a < b)  # Less than
print(a >= b) # Greater than or equal to
print(a <= b) # Less than or equal to
print(a == b) # Equal to
print(a != b) # Not equal to
print(a > 5 and b < 10)  # Logical AND
print(a > 5 or b < 3)   # Logical OR
print(not (a > 5))     # Logical NOT
print(a & b)  # Bitwise AND
print(a | b)  # Bitwise OR
print(a ^ b)  # Bitwise XOR
print(~a)     # Bitwise NOT
print(a << 1) # Left shift
print(a >> 1) # Right shift
print(a)      # Updated value of a
print(a is b) # Identity operator
print(a in [10, 15, 20]) # Membership operator
print(a not in [10, 15, 20]) # Membership operator
