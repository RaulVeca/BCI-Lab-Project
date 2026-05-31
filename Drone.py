# Takeoff, go in fornt, land, takeoff again, go back, land
# With colors :)

from codrone_edu.drone import *
import time

distance = 1

drone = Drone()
drone.pair()

try:
    drone.takeoff()
    drone.hover(1) 
    drone.set_drone_LED(0, 255, 0, 100) # Green

    drone.move_forward(distance, "m", 0.5)
    drone.hover(1)

    drone.land()
    time.sleep(2)      

    drone.takeoff()
    drone.hover(1)
    drone.set_drone_LED(255, 0, 0, 100) # Red

    drone.move_backward(distance, "m", 0.5)
    drone.hover(1)

    drone.set_drone_LED(0, 0, 255, 100) # Blue

except KeyboardInterrupt:
    print("\nStop")

finally:
    drone.set_pitch(0)
    drone.set_roll(0)
    drone.set_yaw(0)
    drone.move(0.1)
    drone.land()
    
    time.sleep(1)
    drone.set_drone_LED(0, 0, 0, 0) # Turn off LEDs
    drone.close()