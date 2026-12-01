
import random
import math

N = 8

def calculate_cost(state):
    conflicts = 0

    for i in range(N):
        for j in range(i + 1, N):
            # Check diagonal conflicts
            if abs(state[i] - state[j]) == abs(i - j):
                conflicts += 1

    return conflicts


def simulated_annealing():
    # One queen in each column; row positions are random
    state = [random.randint(0, N - 1) for _ in range(N)]

    temperature = 100
    cooling_rate = 0.99
    min_temperature = 0.001

    while temperature > min_temperature:

        current_cost = calculate_cost(state)

        if current_cost == 0:
            return state

        # Generate a neighboring state
        new_state = state.copy()

        col = random.randint(0, N - 1)
        new_row = random.randint(0, N - 1)

        new_state[col] = new_row

        new_cost = calculate_cost(new_state)

        delta = new_cost - current_cost

        # Accept better states or sometimes worse states
        if delta < 0:
            state = new_state

        else:
            probability = math.exp(-delta / temperature)

            if random.random() < probability:
                state = new_state

        # Reduce temperature
        temperature *= cooling_rate

    return state if calculate_cost(state) == 0 else None


def print_board(state):
    for row in range(N):
        for col in range(N):
            if state[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()


if __name__ == "__main__":

    solution = simulated_annealing()

    if solution is None:
        print("No solution found.")

    else:
        print("Solution found:")
        print_board(solution)
        print("Conflicts:", calculate_cost(solution))
