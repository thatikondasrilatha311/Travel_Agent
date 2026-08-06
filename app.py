# --------------------------------------------
# AI Travel Planner - Basic Algorithm Workflow
# --------------------------------------------

def parse_user_input():
    print("\nStep 1: Parsing User Input...")

    destination = input("Destination: ").strip()

    while True:
        try:
            days = int(input("Number of days: "))
            if days <= 0:
                print("Days must be greater than 0.")
                continue
            break
        except ValueError:
            print("Enter a valid integer.")

    while True:
        try:
            budget = int(input("Budget (₹): "))
            if budget < 0:
                print("Budget cannot be negative.")
                continue
            break
        except ValueError:
            print("Enter a valid integer.")

    return {
        "destination": destination,
        "days": days,
        "budget": budget
    }


def retrieve_data(user):
    print(f"\nStep 2: Retrieving Real-Time Data for {user['destination']}...")

    # Dummy data (Replace with API later)
    places = [
        {"name": "Museum", "cost": 500, "time": 2},
        {"name": "Beach", "cost": 0, "time": 3},
        {"name": "Zoo", "cost": 300, "time": 2},
        {"name": "Shopping Mall", "cost": 1500, "time": 4},
        {"name": "Temple", "cost": 100, "time": 1}
    ]

    return places


def optimize_itinerary(user, places):
    print("\nStep 3: Optimizing Itinerary...")

    total_cost = 0
    total_time = 0
    itinerary = []

    available_time = user["days"] * 8  # 8 sightseeing hours/day

    for place in places:
        if (total_cost + place["cost"] <= user["budget"] and
                total_time + place["time"] <= available_time):

            itinerary.append(place)
            total_cost += place["cost"]
            total_time += place["time"]

    return itinerary, total_cost, total_time


def validate(user, cost, time):
    print("\nStep 4: Validating Itinerary...")

    available_time = user["days"] * 8

    if cost <= user["budget"]:
        print("✓ Budget Constraint Satisfied")
    else:
        print("✗ Budget Exceeded")

    if time <= available_time:
        print("✓ Time Constraint Satisfied")
    else:
        print("✗ Time Limit Exceeded")

    print("Validation Complete.")


def display(user, itinerary, cost, time):
    print("\n========== FINAL ITINERARY ==========")
    print(f"Destination : {user['destination']}")

    if not itinerary:
        print("No places fit within your budget/time.")
    else:
        for i, place in enumerate(itinerary, start=1):
            print(f"{i}. {place['name']} "
                  f"(₹{place['cost']}, {place['time']} hrs)")

    print("-------------------------------------")
    print(f"Total Cost : ₹{cost}")
    print(f"Total Time : {time} hrs")
    print("=====================================")


def monitor():
    print("\nStep 5: Runtime Monitoring...")

    event = input("Any travel disruption? (yes/no): ").strip().lower()

    if event == "yes":
        print("Generating Plan B...")
        print("Alternative itinerary will be created.")
    else:
        print("Journey continues normally.")


def main():
    user = parse_user_input()

    places = retrieve_data(user)

    itinerary, cost, time = optimize_itinerary(user, places)

    validate(user, cost, time)

    display(user, itinerary, cost, time)

    monitor()


if __name__ == "__main__":
    main()