"""
This module contains all necessary constants that remain unchanged throughout calculations and operations.
"""

COLLISION_DIST = 3.0        # [cm]
LEFT_WALL_DIST = 10.0       # [cm]
FRONT_WALL_DIST = 8.0       # [cm]
CENTERING_DIST = 3.5        # [cm]
SPEED_LEFT = 15             # [%]
SPEED_RIGHT = 15.5          # [%]
MAXIMUM = 20                # [%]   - maximum speed during PD_control drive
K_P = 1/50                  # [-]   - Proportional factor for the PD_control
K_D = 0.5                   # [-]   - Derivative factor for the PD_control
DIRECTION = {               # [-]   - Dictionary for translating calculated dircetion from vertex difference to easier values for further calculating 
    1:  0,                  # [-]   - RIGHT
    -5: 1,                  # [-]   - UP
    -1: 2,                  # [-]   - LEFT
    5:  3                   # [-]   - DOWN
}                           #       - get direction directly from subtracting next position from own position
MAX_SUM_IR = 4000           # [-]   - max value of all 5 infrared sensor values for line tracking
WHITE_SINGLE_IR = 300       # [-]   - value for white ground for one infrared sensor
BLACK_SINGLE_IR = 800       # [-]   - value for black ground for one infrared sensor