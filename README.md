# Robo Maze Project

## Beschreibung
Dieses Repository beinhaltet das Ergebnis des Robot Maze Projekts. Es wurde im Rahmen des Moduls "Programmierpraktikum Cyber-Physical Systems" an der Technischen Universität Berlin im Sommersemester 2024 erstellt.
Ziel des Modul war es, einen Roboter sowie ein Labyrinth zu entwickeln, welches der Roboter autonom durchfahren kann. Genauere Anforderungen sind im Pflichtenheft zu finden.

Ein Funktionsvideo und die Dokumentation ist unter folgendem Link zu finden:
https://tubcloud.tu-berlin.de/s/R7QXA5sj7bK66xg


# Installation Guide

This guide provides step-by-step instructions for setting up the necessary environment and packages required to run your Python application.



## Prerequisites

Ensure that you have administrative access to your system to install the required software.
MacOS is not recommended and can cause problems.



### Python Installation

This project requires Python 3. Follow the instructions below to install Python on your system.



#### For Windows:

1. Download the latest Python 3 installer from the official [Python website](https://www.python.org/downloads/).
2. Run the installer. Make sure to check the box that says "Add Python 3.x to PATH" at the beginning of the installation process.
3. Click on "Install Now".



#### For macOS:

1. You can install Python 3 using Homebrew (a package manager for macOS). 
If you don't have Homebrew installed, you can install it by pasting the following command in a terminal:

    ```bash
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
    ```

2. Once Homebrew is installed, install Python by running:

    ```bash
    brew install python
    ```

3. In System Settings go to `Privacy & Security` -> `Bluetooth`. Activate the Toggle for `Terminal`.


#### For Linux (Debian/Ubuntu):

1. Python 3 is usually installed by default on Ubuntu. If it's not, you can install it by running:

    ```bash
    sudo apt update
    sudo apt install python3
    ```

2. Ensure `pip3` is installed:

    ```bash
    sudo apt install python3-pip
    ```



### Verify Installation

Verify that Python and pip are installed correctly by running the following commands in your terminal:

```bash
python3 --version
pip3 --version
```



## Installing required packages

Install the following Python packages using pip. These packages are necessary for the project's functionality:

```bash
pip3 install python-socketio uvicorn asyncio bleak
```



# Running the application

```bash
python3 remote_client/app.py
```

IMPORTANT:
Your current working directory should be the folder, where THIS file (README.md) is located.

Now you can open the application in your browser of choice:
http://127.0.0.1:8000 



# Using the application

1. Power on the maze and the robot.
2. Connect to the maze by clicking the Connect Maze button.
3. Set the settings for the maze:
    - The Start and Goal position can be moved by clicking on them and on the field you want to move it to.
    - The Start direction can be moved by clicking on the blue arrow.
    - You can change the orientation of the colored walls by clicking on the buttons.
    - You can also cahnge them randomly by clicking the Shuffle button.
    - To toggle if the settings should be immediately mirrored by the maze, click the Auto Send button.
    - When Auto Send is deactivated, use the Apply button to make the maze mirror the current settings.

4. Select the correct robot from the dropdown menu.
5. Connect to the robot by clicking the Connect Robot button.
6. Send the settings to the robot by clicking the Send Graph button.
7. Start the robot by clicking the Start button.



# Stopping the application

1. Disconnect the maze or the robot by clicking the red Disconnect Button if it is visible.
2. If it is not visible anymore, you have successfully disconnected.
3. The application can be stopped by pressing Ctrl + C twice in the terminal window and closing the browser tab.
4. Power off the maze and the robot.
