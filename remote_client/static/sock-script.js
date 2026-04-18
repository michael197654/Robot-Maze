// This script manages interactive maze and robot controls via WebSocket (Socket.IO).
// It handles user interaction for selecting start and goal points on a grid,
// toggling line orientations, connecting/disconnecting maze and robot devices,
// and sending configuration data to a server for remote control.


var socket = io();

const controlElementMaze = document.getElementById('control-element-maze');
const controlElementRobot = document.getElementById('control-element-robot');

const autoButton = document.getElementById('autoButton');
const connectMazeButton = document.getElementById('connectMazeButton');
const connectRobotButton = document.getElementById('connectRobotButton');

const startText = document.getElementById('start-text');
const goalText = document.getElementById('goal-text');
const squares = document.querySelectorAll('.square');
var start = document.getElementsByClassName('square-selected-start')[0];
var goal = document.getElementsByClassName('square-selected-goal')[0];
const positionTracker = document.getElementById('position-tracker');
const directionArrow = document.getElementById('direction');
var state = 'none';
var direction = 0;
var s = 0;
var g = 20;

var autoState = true;
var connectedMaze = false;
var connectedRobot = false;
var connecting = true;
var selectedRobot = 'D8:3A:DD:96:6A:22';

let Lines = new Map([
    ['blueLines', 0],
    ['greenLines', 0],
    ['yellowLines', 0]
]);

function moveStart(obj) {
    start.classList.remove('square-selected-start');
    start.removeEventListener('click', startClickEvent);

    start = obj;
    start.classList.add('square-selected-start');
    start.addEventListener('click', startClickEvent);
    start.style.cursor = 'pointer';
    goal.style.cursor = 'pointer';

    s = Number(start.id.substring(1));
    y = Math.floor(s / 5);
    x = s % 5;
    startText.setAttribute('x', (13.5 + 16 * x) + '%');
    startText.setAttribute('y', (19 + 16 * y) + '%');
    directionArrow.style.transform = 'translate(' + (10 + 16 * x) + '%, ' + (10 + 16 * y) + '%) rotate(' + (-direction * 90) + 'deg)';
    positionTracker.style.transform = 'translate(' + (x * 16 + 18) + '%, ' + (y * 16 + 18) + '%)';
}

function moveGoal(obj) {
    goal.classList.remove('square-selected-goal');
    goal.removeEventListener('click', goalClickEvent);

    goal = obj;
    goal.classList.add('square-selected-goal');
    goal.addEventListener('click', goalClickEvent);
    start.style.cursor = 'pointer';
    goal.style.cursor = 'pointer';

    g = Number(goal.id.substring(1));
    y = Math.floor(g / 5);
    x = g % 5;
    goalText.setAttribute('x', (13.5 + 16 * x) + '%');
    goalText.setAttribute('y', (19 + 16 * y) + '%');
}

function squareClickEvent() {
    switch (state) {
    case 'startClicked':
        if (this == goal)
            return;
        squares.forEach(s => s.style.setProperty('--square-hover-color', 'yellow'));
        squares.forEach(s => s.style.cursor = 'default');

        moveStart(this);

        state = 'none';
        updatePositions()
        break;
    case 'goalClicked':
        if (this == start)
            return;
        squares.forEach(s => s.style.setProperty('--square-hover-color', 'yellow'));
        squares.forEach(s => s.style.cursor = 'default');

        moveGoal(this);

        state = 'none';
        updatePositions()
        break;
    }
}

function startClickEvent() {
    if (state == 'none') {
        squares.forEach(s => s.style.setProperty('--square-hover-color', 'blue'));
        squares.forEach(s => s.style.cursor = 'pointer');
        state = 'startClicked';
    }
}

function goalClickEvent() {
    if (state == 'none') {
        squares.forEach(s => s.style.setProperty('--square-hover-color', 'green'));
        squares.forEach(s => s.style.cursor = 'pointer');
        state = 'goalClicked';
    }
}

squares.forEach(s => s.addEventListener('click', squareClickEvent));
start.addEventListener('click', startClickEvent);
goal.addEventListener('click', goalClickEvent);

directionArrow.addEventListener('click', (event) => {
    direction--;

    y = Math.floor(s / 5);
    x = s % 5;
    directionArrow.style.transform = 'translate(' + (10 + 16 * x) + '%, ' + (10 + 16 * y) + '%) rotate(' + (-direction * 90) + 'deg)';
    updatePositions()
});

connectMazeButton.addEventListener('click', (event) => {
    connectRobotButton.classList.add('disabled');
    connectMazeButton.classList.add('disabled');
    if (!connectedMaze) {
        connectMaze();
        connecting = true;
    }
    else {
        disconnectAll();
    }
});

connectRobotButton.addEventListener('click', (event) => {
    connectRobotButton.classList.add('disabled');
    connectMazeButton.classList.add('disabled');
    if (!connectedRobot) {
        connectRobot(selectedRobot);
        connecting = true;
    }
    else {
        disconnectAll();
    }
});

function updateSelectedRobot() {
    selectedRobot = document.getElementById('selected_robot_dropdown').value;
}

function toggleRotateLine(lineType) {
    var lines = document.getElementsByClassName(lineType);
    if (!Lines.get(lineType)) {
        for (let line of lines) {
            line.style.transform = 'rotate(-90deg)';
        }
    } else {
        for (let line of lines) {
            line.style.transform = 'rotate(0deg)';
        }
    }
    Lines.set(lineType, 1 - Lines.get(lineType));
}

function shuffle() {
    if (Math.random() < 0.5) {
        toggleRotateLine('yellowLines');
    }
    if (Math.random() < 0.5) {
        toggleRotateLine('greenLines');
    }
    if (Math.random() < 0.5) {
        toggleRotateLine('blueLines');
    }
    maybeSendMazeData();
}

function apply() {
    sendMazeData();
}

function changeLine(lineType) {
    toggleRotateLine(lineType);
    maybeSendMazeData();
}

function toggleAuto() {
    if (autoState) {
        autoButton.style.backgroundColor = '#aaaaaa';
    }
    else {
        autoButton.style.backgroundColor = '#865ad1';
    }
    autoState = !autoState;
}

function maybeSendMazeData() {
    if (autoState) {
        sendMazeData();
    }
}

// python functions

function connectMaze() {
    socket.emit('connect_maze');
}

function connectRobot(address) {
    socket.emit('connect_robot', address);
}

function sendStartCommand() {
    controlElementRobot.classList.add('disabled');
    socket.emit('send_start_command');
}

function updatePositions() {
    socket.emit('update_positions', s, (direction % 4 + 4) % 4, g);
}

function sendGraph() {
    controlElementRobot.classList.add('disabled');
    socket.emit('send_graph', s, (direction % 4 + 4) % 4, g);
}

function disconnectAll() {
    socket.emit('disconnect_all');
}

function sendMazeData() {
    socket.emit('write_maze_config', Lines.get('blueLines'), Lines.get('greenLines'), Lines.get('yellowLines'));
}

socket.on('connected_maze', function(data) {
    console.log('connected maze');
    connectedMaze = true;
    connecting = false;
    controlElementMaze.classList.remove('disabled');
    connectMazeButton.textContent = 'Disconnect Maze'
    connectMazeButton.style.backgroundColor = '#f44336';
    connectRobotButton.classList.remove('disabled');
    connectMazeButton.classList.remove('disabled');
});

socket.on('maze_connection_failed', function(data) {
    console.log('maze connection failed');
    connecting = false;
    connectRobotButton.classList.remove('disabled');
    connectMazeButton.classList.remove('disabled');
});

socket.on('disconnected_maze', function(data) {
    console.log('disconnected maze');
    connectedMaze = false;
    controlElementMaze.classList.add('disabled');
    connectMazeButton.textContent = 'Connect Maze';
    connectMazeButton.style.backgroundColor = '#4CAF50';
    connectRobotButton.classList.remove('disabled');
    connectMazeButton.classList.remove('disabled');
});

socket.on('connected_robot', function(data) {
    console.log('connected robot');
    connectedRobot = true;
    connecting = false;
    controlElementRobot.classList.remove('disabled');
    connectRobotButton.textContent = 'Disconnect Robot';
    connectRobotButton.style.backgroundColor = '#f44336';
    connectRobotButton.classList.remove('disabled');
    connectMazeButton.classList.remove('disabled');
});

socket.on('robot_connection_failed', function(data) {
    console.log('robot connection failed');
    connecting = false;
    connectRobotButton.classList.remove('disabled');
    connectMazeButton.classList.remove('disabled');
});

socket.on('disconnected_robot', function(data) {
    console.log('disconnected robot');
    connectedRobot = false;
    controlElementRobot.classList.add('disabled');
    connectRobotButton.textContent = 'Connect Robot';
    connectRobotButton.style.backgroundColor = '#4CAF50';
    connectRobotButton.classList.remove('disabled');
    connectMazeButton.classList.remove('disabled');
});

socket.on('disconnected', function(data) {
    console.log('disconnected all');
    connectedRobot = false;
    connectedMaze = false;
    controlElementRobot.classList.add('disabled');
    controlElementMaze.classList.add('disabled');
    connectRobotButton.textContent = 'Connect Robot';
    connectRobotButton.style.backgroundColor = '#4CAF50';
    connectMazeButton.textContent = 'Connect Maze';
    connectMazeButton.style.backgroundColor = '#4CAF50';
    positionTracker.style.visibility = 'hidden';
    if (!connecting) {
        connectRobotButton.classList.remove('disabled');
        connectMazeButton.classList.remove('disabled');
    }
});

socket.on('robot_update', (data) => {
    y = Math.floor(data / 5);
    x = data % 5;
    positionTracker.style.transform = 'translate(' + (x * 16 + 18) + '%, ' + (y * 16 + 18) + '%)';
});

socket.on('robot_path_begin', (data) => {
    positionTracker.style.visibility = 'visible';
});

socket.on('robot_log', (data) => {
    document.getElementById('log').innerHTML += `<p>robot: ${data}</p>`;
    console.log(`robot: ${data}`);
});

socket.on('first_connection', (data) => {
    console.log(data);
    if (data['config'][0])
        toggleRotateLine('blueLines')
    if (data['config'][1])
        toggleRotateLine('greenLines')
    if (data['config'][2])
        toggleRotateLine('yellowLines')

    moveStart(document.getElementById('s' + data['starting_cell']));
    moveGoal(document.getElementById('s' + data['goal_cell']));

    direction = data['starting_direction'];

    y = Math.floor(s / 5);
    x = s % 5;
    directionArrow.style.transform = 'translate(' + (10 + 16 * x) + '%, ' + (10 + 16 * y) + '%) rotate(' + (-direction * 90) + 'deg)';
});

socket.on('robot_send_complete', (data) => {
    console.log('transmission completed');
    controlElementRobot.classList.remove('disabled');
});
