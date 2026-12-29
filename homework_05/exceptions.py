"""
Объявите следующие исключения:
- LowFuelError
- NotEnoughFuel
- CargoOverload
"""

class LowFuelError(Exception):
    """Ошибка: недостаточно топлива."""
    pass


class NotEnoughFuel(Exception):
    """Ошибка: недостаточно топлива для поездки."""
    pass


class CargoOverload(Exception):
    """Ошибка: превышена допустимая масса груза."""
    pass
