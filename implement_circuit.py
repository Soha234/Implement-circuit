def solve_circuit(A, B, C):
    
    Q = (A & B) | ((B | C) & (B & C))
    
    return Q

print("Truth Table")
print("A | B | C | Q")


for A in [0, 1]:
    for B in [0, 1]:
        for C in [0, 1]:

            result = solve_circuit(A, B, C)

            print(f"{A} | {B} | {C} | {result}")