# Adding path for extern libraries
import sys
sys.path.append('/lib')

# Importing necessary modules
import bluetooth
import time
import ujson as json # type: ignore

# Import modules from the 'src' folder
from src.sensors import Sensors
from src.bfs import bfs_shortest_path
from src.constants import *
from src.config import var

# Import modules from the 'lib' folder
from lib.ble_pico import BLEPICO
from lib.motors import Motor
from lib.tracking_sensor import Tracking_Sensor


# Initialize bluetooth connection for PicoGo
ble = bluetooth.BLE()
uart = BLEPICO(ble) 

# Initialize motor for driving, sensor for ultrasonic and tracking for infrared on the bottom  
motor = Motor()
sensors = Sensors()
tracking = Tracking_Sensor() 


################################
## (Partial) Extern functions ##
################################

def calibrate_tracking():
    """
    Calibrates the tracking sensor by performing specific motor movements and sensor readings.
    
    DISCLAIMER:
    
    Source code from "Line_Tracking2.py":
    https://www.waveshare.com/wiki/PicoGo (last access: 03.06.24)
    
    CHANGES:
    - variable names
    - changed motor values
    - extracted the calibration part from "Line_Tracking2.py"
    
    """
    for i in range(100):
        if(i<25 or i>= 75):
            motor.setMotor(26,-26)
        else:
            motor.setMotor(-30,30)
        tracking.calibrate()
    motor.stop()

def PD_Control():   
    """
    Implements Proportional-Derivative (PD) control algorithm to adjust motor speeds based on positional feedback.
    The var.POSITION is in respective to the line, the "proportional" term should be 0 when we are on the line.
    
    DISCLAIMER:
    
    Source code from "Line_Tracking2.py":
    https://www.waveshare.com/wiki/PicoGo (last access: 03.06.24)
    
    CHANGES:
    - variable names
    - extracted the PD_Control part from "Line_Tracking2.py"
    
    """

    proportional = var.POSITION - 2000
    derivative = proportional - var.LAST_PROPORTIONAL
    var.LAST_PROPORTIONAL = proportional
    power_difference = proportional * K_P  + derivative * K_D
    
    if (power_difference > MAXIMUM):
        power_difference = MAXIMUM
    if (power_difference < - MAXIMUM):
        power_difference = - MAXIMUM

    if (power_difference < 0):
        motor.setMotor(MAXIMUM + power_difference, MAXIMUM)
    else:
        motor.setMotor(MAXIMUM, MAXIMUM - power_difference)

def line_tracking():
    """
    Implements line tracking using infrared sensors to follow lines on the ground.
    
    DISCLAIMER:
    
    Source code from "Line_Tracking2.py":
    https://www.waveshare.com/wiki/PicoGo (last access: 03.06.24)
    
    CHANGES:
    - variable names
    - ultrasonic sensor readings added
    - made more modular: 
        - if reached one horizontal black line or a front wall, check surrounding for walls
        - outsourced PD_Control
        
    """
    var.LAST_PROPORTIONAL = 0
    
    while True:
        var.REACHED_GOAL = reached_goal()
        if var.REACHED_GOAL:
            return True
        
        var.POSITION, var.IR_SENSORS = tracking.readLine()
        var.DIST_FRONT = sensors.read_ultrasonic_front()
        if(var.IR_SENSORS[0] + var.IR_SENSORS[1] + var.IR_SENSORS[2] + var.IR_SENSORS[3] + var.IR_SENSORS[4]) > MAX_SUM_IR:
            return True

        elif 0.0 < var.DIST_FRONT < COLLISION_DIST:
            motor.stop()
            var.FRONT_WALL = True
            return True
        
        else:
            PD_Control()

            
################################
##       Own functions        ##
################################

def logging():
    """
    Writes the contents of var.LOG to a log file named "log.txt".
    """
    with open("log.txt", "w") as file:
        file.write(var.LOG.getvalue())
        
def report_position():
    """
    Reports the current position and orientation of PicoGo back to the client via UART.
    """
    response_data = {
        "position" : f"PicoGo-Position: Node {var.NODE_POS}", 
        "orientation" : f"PicoGo orientation: Node {var.ORIENTATION}"
    }
    uart.write(json.dumps(response_data) + "\n")
            
def on_rx():    
    """
    Handles data received from UART (Bluetooth) and processes commands.
    If received a JSON {"command": "start"} then left hand algorithm shall be used, otherwise shortest path algorithm.
    """
    var.RECEIVED_DATA = uart.read().decode().strip()
    
    if var.RECEIVED_DATA == "start":
        var.BUFFERING = True
        return
    elif var.RECEIVED_DATA == "end":
        var.BUFFERING = False
        var.RECEIVED_DATA = "".join(var.BUFFER)
        var.RECEIVED_DATA = json.loads(var.RECEIVED_DATA)
        var.MAZE = var.RECEIVED_DATA
        var.COMMAND = var.MAZE["command"]
        var.BUFFER = []
    elif var.BUFFERING:
        var.BUFFER.append(var.RECEIVED_DATA)
        return
        
            
def get_distances():
    """
    Reads distances from ultrasonic sensors and stores them in var.DIST_LEFT and var.DIST_FRONT.
    """
    time.sleep(1)
    var.DIST_LEFT = sensors.read_ultrasonic_left()
    time.sleep(1)
    var.DIST_FRONT = sensors.read_ultrasonic_front()
    var.LOG.write(f"FRONT DIST: {var.DIST_FRONT}\nLEFT DIST: {var.DIST_LEFT}\n")
    logging()
    
def wall_detection(): 
    """
    Uses ultrasonic sensors to detect walls in front and on the left of PicoGo.
    """  
    var.FRONT_WALL = False
    var.LEFT_WALL = False
    motor.stop()
    get_distances()    
    
    if 0.0 < var.DIST_LEFT < LEFT_WALL_DIST:
        var.LEFT_WALL = True
    
    if 0.0 < var.DIST_FRONT < FRONT_WALL_DIST:
        var.FRONT_WALL = True
       
    return True

def centering():
    """
    Centers PicoGo within a maze cell using positional feedback.
    """
    var.LOG.write(f"CENTERING\n")
    motor.setMotor(SPEED_LEFT, SPEED_RIGHT)
    time.sleep(0.3)
    motor.stop()
    logging()

def turn_toLine(direction):
    """
    Turns PicoGo in the specified direction until it aligns with a detected line.
    
    Args:
        direction (bool): The direction ('right' or 'left') in which the PicoGo should turn.
                          
    """
    checkpoint = False
    while True:
        var.POSITION, var.IR_SENSORS = tracking.readLine()
        if((var.IR_SENSORS[2]) > BLACK_SINGLE_IR and checkpoint):
            motor.stop()             
            return True
        else:
            if (direction == 'right'):
                motor.right(20)
            elif (direction == 'left'):
                motor.left(20)
            else:
                return False
            
        if((var.IR_SENSORS[2]) < WHITE_SINGLE_IR and not checkpoint):
            checkpoint = True
            
            
def turn(direction):
    """
    Turns PicoGo in the specified direction by a fixed amount of time.
    """
    if direction == 'right':
        motor.right(20)
        time.sleep(0.5)
    else:
        motor.left(20)
        time.sleep(0.6)
    motor.stop()
    
    #turn_toLine(direction)
    
def get_direction(goal):
    """
    Determines the direction PicoGo should turn based on its current orientation and goal orientation.
    
    Args:
        goal (int): Goal orientation  [RIGHT: 0 | UP: 1 | LEFT: 2 | DOWN: 3]
        
    """
    delta = (var.ORIENTATION - goal) % 4
    if delta == 1:
        var.ORIENTATION = (var.ORIENTATION - 1) % 4
        return 'right'
    else:
        var.ORIENTATION = (var.ORIENTATION + 1) % 4
        return 'left'    

def reached_goal():
    """
    Determines if the PicoGo has reached the exit of the maze during the left hand approach
    
    Return:
        bool: If exit has been reached (True) or not (False)
    """ 
    var.POSITION, var.IR_SENSORS = tracking.readLine()  
    goal = var.IR_SENSORS[0] < WHITE_SINGLE_IR and var.IR_SENSORS[1] < WHITE_SINGLE_IR and var.IR_SENSORS[2] < WHITE_SINGLE_IR and var.IR_SENSORS[3] < WHITE_SINGLE_IR and var.IR_SENSORS[4] < WHITE_SINGLE_IR
    if goal:
        return True
    else:
        return False
       
def left_hand():
    """
    Controls PicoGo to navigate the maze using a left-hand rule approach.
    """
    calibrate_tracking()
    time.sleep(3)
    i = 0
    while not var.REACHED_GOAL:
        var.LOG.write(f"ITERATION: {i}\n")
        if not var.FRONT_WALL:
            var.LOG.write(f"LINE_TRACKING\n")
            line_tracking()
            centering()
            wall_detection()
            var.LOG.write(f"AFTER LINE_TRACKING\nFRONT WALL: {var.FRONT_WALL}\nLEFT WALL: {var.LEFT_WALL}\n")
            time.sleep(1)
            if var.REACHED_GOAL:
                break

        if not var.LEFT_WALL :
            turn('left')            
        elif var.FRONT_WALL: 
            turn('right') 
            
        wall_detection()
        time.sleep(1)
        var.LOG.write(f"AFTER TURN\nFRONT WALL: {var.FRONT_WALL}\nLEFT WALL: {var.LEFT_WALL}\n")
        var.LOG.write(f"REACHED GOAL: {var.REACHED_GOAL}\n")
        logging()
        i += 1
        
        
    
def shortest_path():
    """
    Navigates PicoGo through the maze to reach the goal using the BFS algorithm.
    """  
    var.ORIENTATION = var.MAZE["starting_direction"]
    var.NODE_POS = var.MAZE["starting_cell"]
    path = bfs_shortest_path(var.MAZE)
    uart.write(json.dumps({"Path": path}))
    calibrate_tracking()
    time.sleep(2)
    
    i = 1
    while var.NODE_POS != var.MAZE["goal_cell"]:
        dir = DIRECTION[path[i] - var.NODE_POS]
        uart.write(json.dumps({"Position": var.NODE_POS, "Orientation": var.ORIENTATION}))
        while dir != var.ORIENTATION:
            turn(get_direction(dir))
            time.sleep(1)
        line_tracking()
        #time.sleep(1)
        centering()
        time.sleep(0.5) 
        var.NODE_POS = path[i]
        i += 1     

def main():
    uart.irq(handler=on_rx)
    while var.MAZE == None:
        time.sleep(1)
    if var.COMMAND == 'start':
        left_hand()
    else:
        #var.MAZE_RECEIVED = True
        shortest_path()
        uart.write(json.dumps({"Position":f"{var.NODE_POS}", "Orientation": f"{var.ORIENTATION}"}))
        time.sleep(1)
    
if __name__ == "__main__":
    main()
    uart.write(json.dumps({"Status":"Finished"}))
    sensors.buzz()
    time.sleep(1)
    uart.close()
