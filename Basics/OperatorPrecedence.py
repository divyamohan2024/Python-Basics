# Operator Precedence and Operator Associativity
# a+b-c*d
# BODMAS - sequence

# Operator Precedence - - It defines the order in which operations are evaluated in an operation
# eg: 5+3*2 => 5+6 => 11 --> Here multiplication has the highest precedence so it will get evaluated first

a=10
b=20
print(a+b*a) # 210
print(a+b-a)
print(b/a*a)

# Operator Associativity - It defines the direction in which operators are evaluated when 2 operators have the same precedence

print((a+b)*a) # 300 -> bracket gets executed first
print((b-a)+3) # 13