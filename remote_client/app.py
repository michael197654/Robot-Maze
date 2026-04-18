import uvicorn
import socketio
from bluetooth_package import RobotClient, MazeClient
from maze_package import MazeConfig, Maze, Graph

static_files = {
    "/" : "remote_client/static/index.html",
    "/" : "./remote_client/static/"
}

sio = socketio.AsyncServer(async_mode="asgi")
app = socketio.ASGIApp(sio, static_files=static_files)

maze_client = MazeClient("08:B6:1F:27:93:DA")
robot_client = None
robot_addresses = ["D8:3A:DD:96:6A:22", "D8:3A:DD:96:50:70"]

maze = Maze(5,5)
maze.buildMaze()
config = MazeConfig(0,0,0)
graph = Graph(maze)
maze.update_positions(0, 0, 20)


@sio.event
async def connect(sid, environ):
    await sio.emit("first_connection", {
            "config": config.get_config_list(),
            "starting_cell": maze.starting_cell,
            "starting_direction": maze.starting_direction,
            "goal_cell": maze.goal_cell
        }, room=sid)
    if maze_client != None and maze_client.is_connected():
        await sio.emit('connected_maze', {'data': 'connected_maze'}, room=sid)
    if robot_client != None and robot_client.is_connected():
        await sio.emit('connected_robot', {'data': 'connected_robot'}, room=sid)


@sio.event
async def connect_maze(sid):
    await disconnect_all(sid)
    try:
        if await maze_client.connect() == True:
            print("Successfully connected to the maze!")
            await sio.emit('connected_maze', {'data': 'connected_maze'}, room=sid)
    except Exception as e:
        print(f"Failed to connect to the maze: {e}")
    if not maze_client.is_connected():
        await sio.emit('maze_connection_failed', {'data': 'maze_connection_failed'}, room=sid)


@sio.event
async def connect_robot(sid, address):
    global robot_client
    if (not address in robot_addresses):
        print(f"Refusing to connect to unknown bluetooth address {address}")
        return
    await disconnect_all(sid)
    robot_client = RobotClient(address, sio)
    try:
        if await robot_client.connect():
            print("Successfully connected to the robot!")
            await sio.emit('connected_robot', {'data': 'connected_robot'}, room=sid)
    except Exception as e:
        print(f"Failed to connect to the robot: {e}")
    if not robot_client.is_connected():
        await sio.emit('robot_connection_failed', {'data': 'robot_connection_failed'}, room=sid)


@sio.event
async def disconnect_all(sid):
    await disconnect_maze(sid)
    await disconnect_robot(sid)


@sio.event
async def disconnect_maze(sid):
    if maze_client.is_connected():
        print("Attempting to disconnect maze...")
        if await maze_client.disconnect():
            await sio.emit('disconnected', {'data': 'disconnected'}, room=sid)


@sio.event
async def disconnect_robot(sid):
    if robot_client is not None and robot_client.is_connected():
        print("Attempting to disconnect robot...")
        if await robot_client.disconnect():
            await sio.emit('disconnected', {'data': 'disconnected'}, room=sid)


@sio.event
async def write_maze_config(sid, motor1,motor2,motor3):
    config.set_config_with_list([motor1,motor2,motor3])
    maze.update_according_to_config(config)
    try:
        if await maze_client.writeWalls() == True:
            print("Set the config to: ", config.get_config_list())
    except Exception as e:
        print(f"Failed to write configuration: {e}")


@sio.event
async def send_start_command(sid):
    global robot_client
    if robot_client != None:
        await robot_client.send_start_command()
        print("Successfully send start!")
    else:
        print("No robot connected")
        await sio.emit("robot_log", "No robot connected")


@sio.event
async def update_positions(sid, s, d, g):
    maze.update_positions(s, d, g)


@sio.event
async def send_debug_command(sid, name):
    global robot_client
    if robot_client != None:
        await robot_client.send_debug_command(name)
    else:
        print("No robot connected")
        await sio.emit("robot_log", "No robot connected")


@sio.event
async def send_graph(sid, s, d, g):
    maze.update_positions(s, d, g)
    maze.update_according_to_config(config)
    graph.update_positions(maze)
    graph.updateEdges(maze)
    graph.serializeGraph()

    global robot_client
    if robot_client != None:
        await robot_client.send_graph()
        print("Successfully sent graph!")
    else:
        print("No robot connected")
        await sio.emit("robot_log", "No robot connected")


uvicorn.run(app)
