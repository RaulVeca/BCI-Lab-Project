from codrone_edu.drone import *
import time
drone = Drone()
drone.pair()

# Configuration
TARGET_DISTANCE = 300  # 30cm in millimeters
FOLLOW_THRESHOLD = 800 # Stop following if further than 80cm
SAFE_ZONE = 50         
SEARCH_ANGLE = 30      

def get_front_distance():
    """Helper to get front range in mm."""
    # data[20] is the Front range sensor in millimeters 
    sensor_data = drone.get_sensor_data() 
    return sensor_data[20]

def search_for_person():
    """Yaws left and right to find a lost object."""
    print("Person lost! Searching...")
    drone.turn_degree(SEARCH_ANGLE) 
    time.sleep(0.5)
    if get_front_distance() < FOLLOW_THRESHOLD:
        return True
  
    drone.turn_degree(-(SEARCH_ANGLE * 2)) 
    time.sleep(0.5)
    if get_front_distance() < FOLLOW_THRESHOLD:
        return True
    
    drone.turn_degree(SEARCH_ANGLE)
    return False

try:
    drone.takeoff() 
    drone.hover(1)
    
    while True:
        distance = get_front_distance()
        
        # 1. Object Lost Logic
        if distance > FOLLOW_THRESHOLD:
            # Object moved too far or to the side
            found = search_for_person()
            if not found:
                drone.set_pitch(0)
                drone.move() # Hover in place
                continue

        # 2. Follow Logic (Proportional Control)
        error = distance - TARGET_DISTANCE
        
        if abs(error) > SAFE_ZONE:
            # Map the error to a pitch value (power 0-100)
            # A simple multiplier (0.1) can act as a proportional gain
            speed = int(error * 0.1)
            
            # Cap speed for safety
            speed = max(min(speed, 30), -30)
            
            drone.set_pitch(speed) 
            drone.move() 
        else:
            drone.set_pitch(0)
            drone.move()
            
        time.sleep(0.1) # Loop frequency

except KeyboardInterrupt:
    print("Stopping...")
finally:
    drone.land() 
    drone.close()