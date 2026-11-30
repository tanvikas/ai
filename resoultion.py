def resolution(c1, c2):
    for x in c1:
        y = "~" + x if not x.startswith("~") else x[1:]
        if y in c2:
            return (c1 - {x}) | (c2 - {y})
    return None

# Knowledge Base
C1 = {"Food", "~Eats"}
C2 = {"Eats"}
C3 = {"~Food", "Likes"}
C4 = {"~Likes"}

print("FOL RESOLUTION")
print("Initial Clauses:", [C1, C2, C3, C4])

R1 = resolution(C1, C2)
print("\nStep 1:", R1)

R2 = resolution(R1, C3)
print("Step 2:", R2)

R3 = resolution(R2, C4)
print("Step 3:", R3)

if not R3:
    print("\nEmpty Clause: {}")
    print("Goal Proved Successfully!")
else:
    print("Goal Cannot Be Proved")
