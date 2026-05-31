from codrone_edu.drone import *
import time

drone = Drone()
drone.pair()

try:
    drone.takeoff()

    while True:
        distance = drone.get_front_range()

        if 0 < distance < 200:
            drone.flip("back")
            time.sleep(2) 
        
        drone.hover(0.1)

except KeyboardInterrupt:
    print("Stopping...")
finally:
    drone.land()
    drone.close()