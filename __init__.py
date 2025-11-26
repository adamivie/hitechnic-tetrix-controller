"""
HiTechnic Motor Controller Library

Python library for controlling HiTechnic DC Motor Controller for TETRIX robotics.
Supports 6 DC motors and 6 servos.
"""

__version__ = "2.0.0"
__author__ = "Your Name"

from .hitechnic_motor import HiTechnicMotor
from .hitechnic_servo import HiTechnicServo
from .hitechnic_robot import HiTechnicRobot

__all__ = ['HiTechnicMotor', 'HiTechnicServo', 'HiTechnicRobot']
