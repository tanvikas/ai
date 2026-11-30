from itertools import product

for P,Q,R in product([False,True],repeat=3):
    KB=(not Q or P) and (not P or not Q) and (Q or R)

    if KB:
        print(P,Q,R)
        print("KB entails R:",R)
        print("KB entails R->P:",not R or P)
        print("KB entails Q->R:",not Q or R)