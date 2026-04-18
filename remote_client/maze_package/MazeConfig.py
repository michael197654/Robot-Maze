# This module defines a MazeConfig class which implements the Singleton pattern to ensure only one instance of the configuration exists.
# It includes methods to set motor positions, serialize the configuration to a JSON file, and retrieve the configuration in different formats.


import json, os

class MazeConfig:

    _instance = None

    def __new__(cls, *args, **kwargs):
        """
        Create a new Instance of the class if this is the first instance being created. Return existing Instance otherwise
        
        Return: The singleton instance of the class.
        """
        if not cls._instance:
            cls._instance = super(MazeConfig, cls).__new__(cls)
        return cls._instance


    def __init__(self, motor1=0, motor2=0, motor3=0):
        """
        Initialized new instance of a config. It configures the positions of the motors in the maze, where faceing to the east is represented as position 0.
        
        Parameters:
        motor1 (int): Position of motor1. Possible positions: {0,1}
        motor2 (int): Position of motor2. Possible positions: {0,1}
        motor3 (int): Position of motor3. Possible positions: {0,1}
        
        Raises:
        ValueError: If one of the motors is set to an undefined position.
        """
        if not hasattr(self, 'initialized'):
            if 0 <= motor1 <= 1 and 0 <= motor2 <= 1 and 0 <= motor3 <= 1:
                self.motor1 = motor1
                self.motor2 = motor2
                self.motor3 = motor3
                self.initialized = True
                
            else:
                raise ValueError("One of the Engines was given a configuration out of motion range.")


    def set_motor_position(self, motor: int, position: int):
        """
        This method allows to set each motor individually.
        
        Parameters:
        motor (int): Number should be in {1,2,3}. Representing each motor variable.
        position (int) Sets the given motor to the specified position. Possible values are defined by each motor.
            - motor1 has positions {0,1}
            - motor2 has positions {0,1}
            - motor3 has positions {0,1}
        
        Raises:
        ValueError: If either motor or position is undefined.
        """
        if motor not in {1,2,3}:
            raise ValueError("Motor must be 1, 2 or 3.")
        if motor == 1 and position not in {0,1}:
            raise ValueError("motor1 can only be in position 0 or 1.")
        if motor == 2 and position not in {0,1}:
            raise ValueError("motor2 can only be in position 0 or 1.")
        if motor == 3 and position not in {0,1}:
            raise ValueError("motor3 can only be in position 0 or 1.")
        
        if motor == 1:
            self.motor1 = position
            return
        elif motor == 2:
            self.motor2 = position
            return
        elif motor == 3:
            self.motor3 = position
            return
        
        
    def serializeConfig(self):
        """
        Serialize the config into a JSON file. The output file contains a Dictonary of {'M1', 'M2', 'M3'} Where each Mx-key represents one motor with its current position. 
        The position is represented as an Integer and reflects the facing direction of the wall, where E = 0, N = 1, W = 2, S = 3. Working directory should be /remote_client

        Output:
        config.json: Outputs a JSON file containing the data.
        """
        #checks whether directory exists, and creates it if not
        directory = 'remote_client/data'
        if not os.path.exists(directory):
            os.makedirs(directory)

        data = {"M1": self.motor1, "M2": self.motor2, "M3": self.motor3}
        with open(f'{directory}/config.json', 'w') as file:
            json.dump(data, file, indent=None)
            
    def get_config_as_bytearray(self):
        """
        Return the current configuration of motors as a bytearray in the form of [motor1,motor2,motor3].
        
        Return:
        (bytearray): A bytearray of motor positions.
        """
        return bytearray([self.motor1, self.motor2, self.motor3])
    
    
    def get_config_list(self):
        """
        Return the current configuration of motors as a list in the form of [motor1,motor2,motor3].
        
        Return:
        (list): A list of motor positions.
        """
        return [self.motor1, self.motor2, self.motor3]
    

    def set_config_with_list(self, config: list):
        """
        Sets the motor values according to a list of the form [motor1,motor2,motor3]. The values should be within the specified ranges.
        
        Parameters:
        config (list): A list of the form [motor1,motor2,motor3].
        """
        if 0 <= config[0] <= 1 and 0 <= config[1] <= 1 and 0 <= config[2] <= 1:
            self.motor1 = config[0]
            self.motor2 = config[1]
            self.motor3 = config[2]
        else:
            raise ValueError("One of the Engines was given a configuration out of motion range.")

    
