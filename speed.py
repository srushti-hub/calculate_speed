import sys

def calculate_speed(distance, time):
    return distance / time

# --- If command-line arguments exist ---
# Example: python speed.py 100 2
if len(sys.argv) == 3:
    distance = float(sys.argv[1])
    time = float(sys.argv[2])
    speed = calculate_speed(distance, time)
    print("Speed =", speed, "units/time")

# --- If no command-line arguments, ask user input ---
else:
    distance = float(input("Enter distance: "))
    time = float(input("Enter time: "))
    speed = calculate_speed(distance, time)
    print("Speed =", speed, "units/time")