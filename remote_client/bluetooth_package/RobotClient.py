# This module defines a RobotClient class to manage Bluetooth communication with a robot device.
# It uses the bleak library for BLE connections and socketio for real-time communication.
# The class provides methods for connecting, sending commands, handling notifications, and disconnecting from the device.


import asyncio, json, socketio
from bleak import BleakClient

class RobotClient:

    def __init__(self, address, sio : socketio.AsyncServer):
        """
        Initiliaze a new Instance of a RobotClient, using the Bluetooth MAC-Address of the remote device.

        Parameters:
        address (str): Bluetooth MAC-address of remote device.
        """
        self.address = address
        self.sio = sio


    def is_connected(self):
        return self.client.is_connected


    async def connect(self):
        """
        Try to connect to the remote device via BLE. Throw exception on failure.

        Returns:
        (bool): True if the connection was successfully established to the robot, False otherwise.

        Raises:
        Exception on failure.
        """
        UUID_UART_NOTIFY = "6E400003-B5A3-F393-E0A9-E50E24DCCA9E"
        self.client = BleakClient(self.address, disconnected_callback=self.disconnected_handler)
        try:
            await self.log(f"Attempting to connect to the robot with the address: {self.address}")
            await self.client.connect()
            await self.log(f"Connected to the robot with address: {self.address}")
            await self.client.start_notify(UUID_UART_NOTIFY, self.notify_handler)
            return True
        except Exception as e:
            await self.log(f"Failed to connect to the robot: {e}")
            return False


    async def notify_handler(self, sender, data):
        """
        Gets called asynchronously whenever the robot responds via BLE.

        This method logs the response to the console and the user's browser page.
        """
        try:
            received_data = json.loads(data.decode().strip())
            await self.log(f"Response: {received_data}")
            if "Position" in received_data:
                await self.sio.emit('robot_update', received_data["Position"])
            if "Path" in received_data:
                await self.sio.emit('robot_path_begin', received_data["Path"][0])
        except json.JSONDecodeError:
            await self.log("Received data is not valid JSON")


    def disconnected_handler(self, sender):
        asyncio.gather(self.log("Robot disconnected!"), self.sio.emit("disconnected"))


    async def send_start_command(self):
        """
        Asynchronously sends a start command to the robot via BLE.

        This method writes a predefined command to a BLE characteristic identified by a specific UUID.
        It sends a command intended to start the robot, encoded in JSON.
        The method handles errors during the communication process and provides feedback on the success of the operation.

        Returns:
        (bool): True if the command was successfully sent, False otherwise.

        Raises:
        Exception: Logs an error message if the command fails to be sent.
        """
        command = "{\"command\": \"start\"}".encode("utf-8")
        await self._send(command)


    async def send_debug_command(self, name):
        UUID_START_COMMAND = "6E400002-B5A3-F393-E0A9-E50E24DCCA9E"
        command = ("{\"debug_command\": \"" + name + "\"}").encode("utf-8")
        try:
            await self.client.write_gatt_char(UUID_START_COMMAND, command)
            return True
        except Exception as e:
            await self.log(f"Failed to send command to robot: {e}")
            return False


    async def send_graph(self):
        """
        Asynchronously sends a graph data structure from a JSON file to the robot via BLE.

        This method reads a JSON file that represents a graph and sends it over BLE
        in chunks defined by the BLE's MTU (Maximum Transmission Unit). The JSON file was encoded using utf-8.
        It uses a specific UUID for the characteristic that handles graph data on the robot.
        The method handles potential errors that may occur during the transmission.

        A delay of 0.1 sec is implemented between sending chunks to prevent overwhelming the BLE receiver on the robot.

        Raises:
        Exception: Logs an error if a chunk fails to be sent.

        Notes:
            - The JSON file containing the graph data is expected to be located at 'remote_client/data/graph.json'.
            - Format: The chunks are strings, encoded in utf-8 and need to be concatinated at the recieving end.
        """
        with open("remote_client/data/graph.json", 'r') as file:
            data = json.load(file)  # Load JSON data from file
            data["command"] = "bfs"
            data = json.dumps(data)
            data = data.encode('utf-8')

        await self._send(data)


    async def _send(self, bytes_data):
        await self.sio.emit("robot_send_begin")
        UUID_WRITE = "6E400002-B5A3-F393-E0A9-E50E24DCCA9E"
        mtu_size = 20 # Maximum transmission unit in bytes
        chunks = [bytes_data[i:i + mtu_size] for i in range(0, len(bytes_data), mtu_size)]

        await self.client.write_gatt_char(UUID_WRITE, "start".encode("utf-8"))
        for chunk in chunks:
            try:
                print(chunk)
                await self.client.write_gatt_char(UUID_WRITE, chunk)
            except Exception as e:
                await self.log(f"Failed to send chunk to robot: {e}")
            await asyncio.sleep(0.1)  # Small delay to prevent overwhelming the receiver
        await self.client.write_gatt_char(UUID_WRITE, "end".encode("utf-8"))
        await self.sio.emit("robot_send_complete")


    def json_file_to_bytes(self, file_path):
        """
        Converts a JSON file to a bytes object suitable for transmission or processing.

        Parameters:
        file_path (str): The path to the JSON file that needs to be converted into bytes.

        Returns:
        bytes: The byte representation of the JSON data.

        Raises:
        FileNotFoundError: If the JSON file does not exist at the specified path.
        IOError: If the file could not be opened or read.
        ValueError: If the file content is not valid JSON.
        """
        with open(file_path, 'r') as file:
            data = json.load(file)  # Load JSON data from file
            json_string = json.dumps(data)  # Convert JSON object to string
            return json_string.encode('utf-8')  # Convert string to bytes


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
            print("Successfully disconnected from robot!")
            return True
        except Exception as e:
            print(f"Failed to disconnect from the robot: {e}")
            return False


    async def log(self, str):
        """
        Asynchronously logs a message to the console and sends it to the websocket to be displayed in the users browser.

        Parameters:
        str (str): The message to be logged.
        """
        print(str)
        #await self.sio.emit("robot_log", str)
