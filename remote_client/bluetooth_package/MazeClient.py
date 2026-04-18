# This module defines a MazeClient class to manage Bluetooth communication with a maze device.
# It uses the bleak library to handle BLE connections and MazeConfig for configuration management.
# The class provides methods for connecting, reading, writing configurations, and disconnecting from the device.


import asyncio
from bleak import BleakClient
from maze_package import MazeConfig

class MazeClient:

    def __init__(self, address):
        """
        Initiliaze a new Instance of a MazeClient, using the Bluetooth MAC-Address of the remote device.

        Parameters:
        address (str): Bluetooth MAC-address of remote device.
        """
        self.address = address
        self.client = BleakClient(self.address)
        self.config = MazeConfig()


    def is_connected(self):
        return self.client.is_connected


    async def connect(self):
        """
        Try to connect to the remote device via BLE. Throw exception on failure.

        Returns:
        (bool): True if the connection was successfully established to the maze, False otherwise.

        Raises:
        Exception on failure.
        """
        try:
            await self.client.connect()
            print("Maze connected!")
            return True
        except Exception as e:
            print(f"Failed to connect to the maze: {e}")
            return False


    async def writeWalls(self):
        """
        Asynchronously writes the current configuration of the walls to a BLE device using a predefined UUID.

        This method attempts to send the wall configuration stored in the instance's `config` attribute 
        to the maze. The configuration is sent as a bytearray to a characteristic 
        specified by a UUID. The method handles any exceptions that may occur during the transmission 
        and logs an appropriate message to the console.

        Returns:
        (bool): True if the configuration was successfully written to the device, False otherwise.

        Raises:
        Exception: Outputs an error message to the console if writing the configuration fails.
        
        Notes:
            - Format: Expected to be a bytearray of length 3. Each Byte represents one motor.
                      Possible positions:
                        -motor1 = {0,1}
                        -motor2 = {0,1}
                        -motor3 = {0,1}
                      Where 0 represents the wall facing East.

                      Example: 
                        [0,1,1]
                        The bytearray would be represented as "0x000101".
        """
        UUID_MAZE_CONFIG_WRITE = "19b10002-e8f2-537e-4f6c-d104768a1214"
        try:
            await self.client.write_gatt_char(UUID_MAZE_CONFIG_WRITE, self.config.get_config_as_bytearray())
        except Exception as e:
            print(f"Failed to write configuration: {e}")
            await self.client.disconnect()
            return False


    async def readWalls(self):
        """
        Asynchronously reads the walls configuration from the BLE maze using a predefined UUID and updates the local configuration.

        This method fetches the wall configuration from a connected BLE device using the GATT characteristic 
        specified by a UUID. The received data is expected to be a bytearray, which is converted to a list and 
        used to update the current configuration of the instance.

        Returns:
        (bool): True if the configuration was successfully read and updated, False otherwise.

        Raises:
        Exception: Logs an error message to the console if the read operation fails.

        Notes:
            - Format: Expected to be a bytearray of length 3. Each Byte represents one motor.
                      Possible positions:
                        -motor1 = {0,1}
                        -motor2 = {0,1}
                        -motor3 = {0,1}
                      Where 0 represents the wall facing East.

                      Example: 
                        [0,1,1]
                        The bytearray would be represented as "0x000101".
        """
        UUID_MAZE_CONFIG_READ = "23e4a6d6-1c87-46a4-a826-5d23237c5ed1"
        try:
            new_config = await self.client.read_gatt_char(UUID_MAZE_CONFIG_READ)
            self.config.set_config_with_list(list(new_config))
            return True
        except Exception as e:
            print(f"Failed to read configuration: {e}")
            await self.disconnect()
            return False


    async def disconnect(self):
        """
        Asynchronously disconnects the BLE client.

        This method handles the disconnection process for an established BLE connection using the `bleak` library's 
        disconnect method. It's crucial to call this method to cleanly close the connection when the communication 
        with the BLE maze is no longer needed or before shutting down the application.

        Raises:
        Exception: If the disconnection process fails, an exception is raised detailing the issue.
        """
        try:
            await self.client.disconnect()
            print("Successfully disconnected from maze!")
            return True
        except Exception as e:
            print(f"Failed to disconnect from the maze: {e}")
            return False
