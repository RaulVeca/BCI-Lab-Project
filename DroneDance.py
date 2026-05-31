from codrone_edu.drone import *

drone = Drone()
drone.pair()

# Take off
drone.takeoff()
drone.hover(1)  # Stabilize for 1 second

# --- Move 3 cm forward ---
drone.set_pitch(30) # move forward for 1 second
drone.move(4)

# --- Do 2 full 360° spins ---
for i in range(2):
    drone.turn_left(360)
    drone.hover(1)

# --- Make a noise (3-note beep sequence) ---
drone.drone_buzzer(600, 300)
drone.drone_buzzer(800, 300)
drone.drone_buzzer(1000, 500)

drone.hover(1)

# --- Move 3 cm backward to return ---
drone.set_pitch(-30) # move forward for 1 second
drone.move(4)

# --- Land ---
drone.land()
drone.close()