"""Alarm output: terminal bell on a PC, GPIO buzzer on a Raspberry Pi."""


class Alarm:
    def __init__(self, gpio_pin: int | None = None):
        self.buzzer = None
        if gpio_pin is not None:
            from gpiozero import Buzzer
            self.buzzer = Buzzer(gpio_pin)

    def set(self, on: bool) -> None:
        if self.buzzer is not None:
            self.buzzer.value = on
        elif on:
            print("\a", end="", flush=True)
