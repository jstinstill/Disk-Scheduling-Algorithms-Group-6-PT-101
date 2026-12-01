# ============================================================
# DISK SCHEDULING SIMULATOR
# ============================================================
# A Python-based simulation of disk scheduling algorithms.
# Created for educational purposes in Operating Systems.
# ============================================================

def get_number(explanation, prompt, minimum=None, maximum=None, rule=""):
    if explanation != "":
        print("\n" + explanation)
    while True:
        text = input(prompt)

        # Error handling: Is it a whole number?
        try:
            number = int(text)
        except ValueError:
            print(f"  ERROR: '{text}' is not a whole number.")
            print("  Letters, symbols, decimals, and blank entries are not accepted.")
            print("  Please enter digits only (example: 25).")
            continue

        # Error handling 2: Is it inside the allowed range?
        if (minimum is not None and number < minimum) or \
           (maximum is not None and number > maximum):
            print(f"  ERROR: {number} is invalid. {rule}")
            continue

        return number
        
def get_inputs():
    low = get_number(
        "Please enter a whole number for the MINIMUM disk cylinder (usually 0).",
        "Minimum Disk Cylinder: ",
        minimum = 0, # Minimum value for the disk cylinder
        rule = "Cylinder numbers cannot be negative. Enter 0 or higher.")

    high = get_number(
        "Please enter a whole number for the MAXIMUM disk cylinder (example: 199).\n"
        "It must be greater than the minimum cylinder.",
        "Maximum Disk Cylinder: ",
        minimum = low + 1, # Minimum value for the maximum cylinder must be greater than the minimum
        rule=f"The maximum must be GREATER than the minimum ({low}), "
             "so the disk range is invalid.")

    head = get_number(
        f"Please enter a whole number for the INITIAL HEAD position.\n"
        f"It must be inside the disk range ({low} to {high}).",
        "Initial Head Position: ",
        minimum = low, maximum = high, # Minimum and maximum values for the head position
        rule = f"The head must be inside the disk range ({low} to {high}).")

    n = get_number(
        "Please enter how many requests are in the queue (a whole number, at least 1).",
        "Number of Requests: ",
        minimum = 1, # Minimum value for the number of requests
        rule = "There must be at least 1 request to schedule.")

    print(f"\nNow enter each request as a whole number from {low} to {high}.")
    print("Requests outside this range are rejected and asked for again.")
    requests = []
    for i in range(n):
        r = get_number("", f"Request {i + 1}: ", minimum=low, maximum=high,
                       rule=f"A request must be inside the disk range ({low} to {high}).")
        requests.append(r)

    return low, high, head, requests

def get_direction():
    print("\nPlease enter the initial SCAN direction as a word:")
    print("  up   = the head moves toward the MAXIMUM cylinder first")
    print("  down = the head moves toward the MINIMUM cylinder first")
    direction = input("Initial SCAN Direction (up/down): ").strip().lower()
    while direction != "up" and direction != "down":
        print(f"  ERROR: '{direction}' is not valid. Only the words 'up' or 'down' are accepted.")
        direction = input("Initial SCAN Direction (up/down): ").strip().lower()
    return direction

# ---------- ALGORITHMS (each returns the visiting order) ----------
def fcfs(head, requests):
    # First Come First Served: same order as the queue
    return list(requests)

def sstf(head, requests):
    # Shortest Seek Time First: always go to the nearest request
    remaining = list(requests)
    current = head
    order = []
    while len(remaining) > 0:
        closest = remaining[0]
        for r in remaining:
            if abs(r - current) < abs(closest - current):
                closest = r
        remaining.remove(closest)
        order.append(closest)
        current = closest
    return order
    
def scan(head, requests, low, high, direction):
    # Elevator: go one way to the disk END, then it will reverse
    smaller = sorted([r for r in requests if r < head])
    bigger = sorted([r for r in requests if r >= head])

    if direction == "up":
        order = bigger
        if len(smaller) > 0:
            order.append(high)       # It will go to the maximum boundary
            order += smaller[::-1]   # Then it will go down from largest
    else:
        order = smaller[::-1]
        if len(bigger) > 0:
            order.append(low)        # It will go to the minimum boundary
            order += bigger          # Then it will go up from smallest
    return order


# ---------- OUTPUT ----------
EXPLAIN = {
    "FCFS": "FCFS serves the requests in the same order they were entered.",
    "SSTF": "SSTF always serves the request closest to the current head position.",
    "SCAN": "SCAN moves in one direction until the disk boundary, then reverses.",
}


def total_movement(head, order):
    total = 0
    current = head
    for cylinder in order:
        total += abs(cylinder - current)
        current = cylinder
    return total


def show_result(name, head, requests, order):
    print("\n======== DISK SCHEDULING -", name,"========")
    print(EXPLAIN[name])
    print("\nInitial Head  :", head)
    print("Request Queue :", *requests)

    print("\nService Sequence: ", head, end="")
    for cylinder in order:
        print(" ->", cylinder, end="")
    print("\n")

    print("Movement = |To - From| (the distance the head travels in each step)")
    print(f"{'Step':<6}{'From':<7}{'To':<6}Movement")
    current = head
    total = 0
    step = 1
    for cylinder in order:
        move = abs(cylinder - current)
        total += move
        note = "" if cylinder in requests else "  (disk boundary)"
        print(f"{step:<6}{current:<7}{cylinder:<6}{move:<4} = |{cylinder} - {current}|{note}")
        current = cylinder
        step += 1

    print("\nTotal Head Movement:", total, "cylinders")
    return total



def compare(head, requests, low, high, direction):

    results = {
        "FCFS": fcfs(head, requests),
        "SSTF": sstf(head, requests),
        "SCAN": scan(head, requests, low, high, direction)
    }

    totals = {}

    # Calculate total movement for each algorithm
    for name, order in results.items():
        totals[name] = total_movement(head, order)

    # Find the algorithm with the least movement
    best_name = min(totals, key=totals.get)
    best_total = totals[best_name]

    # Find the algorithm with the most movement
    worst_name = max(totals, key=totals.get)
    worst_total = totals[worst_name]

    # Display comparison
    print("\n========== ALGORITHM COMPARISON ==========")
    print(f"{'Algorithm':<15}{'Total Movement':<18}{'Difference'}")
    print("------------------------------------------")

    for name, total in totals.items():

        difference = total - best_total

        if difference == 0:
            status = "BEST"
        else:
            status = f"+{difference} cylinders"

        print(f"{name:<15}{total:<18}{status}")

    print("------------------------------------------")

    print("\nBest Algorithm :", best_name)
    print("Least Movement :", best_total, "cylinders")
    print("Most Movement  :", worst_total, "cylinders")
    print("Difference     :", worst_total - best_total, "cylinders")

    print("==========================================")


while True:
    print("=========================================================")
    print("                DISK SCHEDULING SIMULATOR                ")
    print("=========================================================")
    print("Welcome to the simulation tool for operating system disk")
    print("scheduling algorithms and head movement analysis!\n")
    print("1. FCFS")
    print("2. SSTF")
    print("3. SCAN (Elevator)")
    print("4. Compare Algorithms")
    print("5. Exit")
    
    # Error handling: Get a valid choice from the user
    choice = get_number(
        "\nPlease enter the number of your choice (a whole number from 1 to 5).",
        "Select Algorithm: ",
        minimum = 1, maximum = 5,
        rule="That is not on the menu. Choose a number from 1 to 5.")

    if choice == 5:
        print("Goodbye!")
        break

    low, high, head, requests = get_inputs()

    if choice == 1:
        show_result("FCFS", head, requests, fcfs(head, requests))
    elif choice == 2:
        show_result("SSTF", head, requests, sstf(head, requests))
    elif choice == 3:
        direction = get_direction()
        show_result("SCAN", head, requests, scan(head, requests, low, high, direction))
    else:
        direction = get_direction()
        compare(head, requests, low, high, direction)
