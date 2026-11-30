import heapq

def manhattan_distance(state, goal):
    distance = 0

    for i in range(9):
        tile = state[i]

        if tile == 0:
            continue

        goal_pos = goal.index(tile)

        current_row = i // 3
        current_col = i % 3

        goal_row = goal_pos // 3
        goal_col = goal_pos % 3

        distance += abs(current_row - goal_row)
        distance += abs(current_col - goal_col)

    return distance


def get_neighbors(state):
    neighbors = []
    zero = state.index(0)

    row = zero // 3
    col = zero % 3

    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for dr, dc in moves:
        nr = row + dr
        nc = col + dc

        if 0 <= nr < 3 and 0 <= nc < 3:
            new_zero = nr * 3 + nc

            new_state = list(state)
            new_state[zero], new_state[new_zero] = (
                new_state[new_zero], new_state[zero]
            )

            neighbors.append(tuple(new_state))

    return neighbors


def astar(initial, goal):
    open_list = []
    heapq.heappush(
        open_list, (manhattan_distance(initial, goal), 0, initial)
    )

    g_cost = {initial: 0}
    parent = {initial: None}

    while open_list:
        f, g, current = heapq.heappop(open_list)

        if g != g_cost.get(current):
            continue

        if current == goal:
            path = []
            state = current

            while state is not None:
                path.append(state)
                state = parent[state]

            path.reverse()

            print("\nSolution Path:")

            for state in path:
                for i in range(0, 9, 3):
                    print(state[i:i + 3])
                print()

            print("Minimum moves:", len(path) - 1)
            return

        for neighbor in get_neighbors(current):
            new_g = g + 1

            if new_g < g_cost.get(neighbor, float("inf")):
                g_cost[neighbor] = new_g
                parent[neighbor] = current

                h = manhattan_distance(neighbor, goal)
                heapq.heappush(
                    open_list, (new_g + h, new_g, neighbor)
                )

    print("No solution found.")


initial = (2, 8, 3,
           1, 6, 4,
           7, 0, 5)

goal = (1, 2, 3,
        8, 0, 4,
        7, 6, 5)

print("A* Search - Manhattan Distance Heuristic")
astar(initial, goal)