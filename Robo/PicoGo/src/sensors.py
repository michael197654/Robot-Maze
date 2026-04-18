"""
This module contains functions to calculate distances with the sensor readings of the ultrasonics at the front and left of the PicoGo.
Additionally are the infrared sensor readings from the front, but not currently in useage.

"""

from machine import Pin, time_pulse_us
import utime

class Sensors:
    def __init__(self):
        # Initialize infrared sensors
        self.infrared_right = Pin(2, Pin.IN)
        self.infrared_left = Pin(3, Pin.IN)
        
        # Initialize ultrasonic sensors
        self.echo_pin_front = Pin(15, Pin.IN)
        self.trig_pin_front = Pin(14, Pin.OUT)
        self.echo_pin_left = Pin(9, Pin.IN)
        self.trig_pin_left = Pin(8, Pin.OUT)  
        
        # Initialize buzzer for accoustic feedback
        self.buzzer = Pin(4, Pin.OUT)


    def read_ultrasonic_left(self):
        """
        Reads the distance from the left ultrasonic sensor.

        Returns:
            float: Distance in centimeters.
        """

        self.trig_pin_left.value(0)
        self.echo_pin_left.value(0)
        utime.sleep_us(5)
        self.trig_pin_left.value(1)
        utime.sleep_us(10)
        self.trig_pin_left.value(0)

        duration = time_pulse_us(self.echo_pin_left, 1, 30000)

        distance = (343 * duration * 10 ** (-4)) / 2

        return distance

    def read_ultrasonic_front(self):
        """
        Reads the distance from the front ultrasonic sensor.

        Returns:
            float: Distance in centimeters.
        """

        self.trig_pin_front.value(0)
        self.echo_pin_front.value(0)
        utime.sleep_us(5)
        self.trig_pin_front.value(1)
        utime.sleep_us(10)
        self.trig_pin_front.value(0)

        duration = time_pulse_us(self.echo_pin_front, 1, 30000)

        distance = (343 * duration * 10 ** (-4)) / 2

        return distance
    
    def buzz(self):
        self.buzzer.value(1)
        utime.sleep(1)
        self.buzzer.value(0)

    # Not used anymore
    def read_infrared(self):
        """
        Reads the values from left and right infrared sensors.

        Returns:
            tuple: Tuple containing values from left and right infrared sensors (int, int).
        """
        return (self.infrared_left.value(), self.infrared_right.value())
        

