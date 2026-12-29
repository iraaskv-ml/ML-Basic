"""
Доработайте класс `Vehicle`
"""

from abc import ABC
from homework_05 import exceptions

class Vehicle(ABC):
    weight = 0
    started = False
    fuel = 0
    fuel_consumption = 0

    def __init__(self, weight, fuel, fuel_consumption):
        self.weight = weight
        self.fuel = fuel
        self.fuel_consumption = fuel_consumption

    def start(self):
        if not self.started:
            if self.fuel > 0:
                self.started = True
            else:
                raise exceptions.LowFuelError("Недостаточно топлива!")

    def move(self, distance):
        fuel_needed = distance * self.fuel_consumption

        if self.fuel >= fuel_needed:
            self.fuel -= fuel_needed
        else:
            raise exceptions.NotEnoughFuel("Недостаточно топлива для движения!")
