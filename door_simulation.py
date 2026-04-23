def get_user_type():
    print("Select user type approaching the door:")
    print("1. Wheelchair user")
    print("2. Elderly user")
    print("3. Standard user")
    print("4. Unknown user")

    choice = input("Enter choice (1-4): ")
    return choice


def decide_door_behavior(user_type):
    if user_type == "1":
        return "Wheelchair user detected", 10
    elif user_type == "2":
        return "Elderly user detected", 7
    elif user_type == "3":
        return "Standard user detected", 3
    else:
        return "Unknown user detected", 3


def run_door_system():
    print("\n--- SMART DOOR SYSTEM START ---")

    user_type = get_user_type()

    message, hold_time = decide_door_behavior(user_type)

    print(f"\nObserve: {message}")
    print("Interpret: Determining accessibility needs...")
    print("Decide: Selecting door behavior...")
    print("Act: Door opening...")
    print(f"Hold Time: {hold_time} seconds")
    print("Door closing...")

    print("--- SYSTEM COMPLETE ---\n")


if __name__ == "__main__":
    run_door_system()
