from io import StringIO

class Variables:
    def __init__(self) -> None:                
        """
        Class to define and initialize variables used in the PicoGo control system.

        Attributes:
            BUFFER (list): Received data will be stored here, if the data is to large for one whole transmission
            BUFFERING (bool): A flag for the case that the buffer has to be used
            MAZE (dict): The transmitted maze JSON will be stored here.
            LAST_PROPORTIONAL (int): Value used for PD control.
            DIST_FRONT (float): Distance value from the front ultrasonic sensor in centimeters.
            DIST_LEFT (float): Distance value from the left ultrasonic sensor in centimeters.
            POSITION (int): TRSensor value representing position.
            IR_SENSORS (list): List of 5 integers representing TRSensor values from infrared sensors.
            NODE_POS (int): Current position inside the maze grid.
            ORIENTATION (int): Orientation inside the maze of the PicoGo.
                                Values: 0 (RIGHT), 1 (UP), 2 (LEFT), 3 (DOWN).
            PATH (list): List of nodes to drive to.
            RECEIVED_DATA (str or None): String received from the remote client.
            COMMAND (str or None): Extracted command from RECEIVED_DATA. Mainly used, if left hand algorithm shall be used.
            RESPONSE (str or None): String response for the remote client.
            FRONT_WALL (bool): Flag indicating presence of a front wall.
            LEFT_WALL (bool): Flag indicating presence of a left wall.
            MAZE_RECEIVED (bool): Flag indicating remote client has transmitted the maze JSON.
            LOG (StringIO): Logging variable for capturing logs.
        """
        self.BUFFER = []
        self.BUFFERING = False
        self.MAZE = None
        self.LAST_PROPORTIONAL = 0
        self.DIST_FRONT = 0.0
        self.DIST_LEFT = 0.0
        self.POSITION = 0
        self.IR_SENSORS = [0] * 5
        self.NODE_POS = 0
        self.ORIENTATION = 0
        self.PATH = []
        self.RECEIVED_DATA = None
        self.COMMAND = None
        self.RESPONSE = None
        self.FRONT_WALL = False
        self.LEFT_WALL = False
        self.MAZE_RECEIVED = False
        self.REACHED_GOAL = False
        self.LOG = StringIO()

# Create an instance of the Variables class            
var = Variables()
        