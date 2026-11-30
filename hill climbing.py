
import random


def calculate_cost(state, n):
    cost = 0

    for i in range(n):
        for j in range(i + 1, n):
            if state[i] == state[j]:
                cost += 1
            elif abs(state[i] - state[j]) == abs(i - j):
                cost += 1

    return cost


def display_board(state, n):
    for row in range(n):
        for col in range(n):
            if state[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()


def generate_neighbors(state, n):
    neighbors = []

    for col in range(n):
        for row in range(n):
            if row != state[col]:
                new_state = state.copy()
                new_state[col] = row
                neighbors.append(new_state)

    return neighbors


def hill_climbing(n):
    state = [random.randint(0, n - 1) for _ in range(n)]

    print("\nInitial Board:")
    display_board(state, n)

    cost = calculate_cost(state, n)
    print("Number of attacking pairs:", cost)

    print("\nApplying Hill Climbing...")

    while cost != 0:
        neighbors = generate_neighbors(state, n)

        best_state = state
        best_cost = cost

        for neighbor in neighbors:
            neighbor_cost = calculate_cost(neighbor, n)

            print("Neighbor:", neighbor,
                  "Cost:", neighbor_cost)

            if neighbor_cost < best_cost:
                best_state = neighbor
                best_cost = neighbor_cost

        if best_cost < cost:
            state = best_state
            cost = best_cost

            print("\nMoving to better neighbor:")
            display_board(state, n)
            print("Number of attacking pairs:", cost)

        else:
            print("\nLocal minimum reached.")
            print("Restarting with a new random arrangement...")

            state = [
                random.randint(0, n - 1)
                for _ in range(n)
            ]
            cost = calculate_cost(state, n)

    print("\nSolution Found!")

    print("\nFinal Board:")
    display_board(state, n)

    print("Number of attacking pairs:", cost)


def main():
    n = int(input("Enter the number of queens: "))

    if n < 1:
        print("Invalid input.")
        return

    hill_climbing(n)


if __name__ == "__main__":
    main()
