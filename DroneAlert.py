from codrone_edu.drone import *

drone = Drone()
drone.pair()

try:
    drone.takeoff()

    while True:
        distance = drone.get_front_range()
        
        if 0 < distance < 500:
            drone.set_controller_LED(255, 0, 0, 100) # Red 
            drone.drone_buzzer(2000, 100) # High pitch beep
        else:
            drone.set_controller_LED(0, 255, 0, 50) # Safe 

        drone.hover(0.1)
            
except KeyboardInterrupt:
    print("Stop.")
finally:
    drone.land()
    drone.close()