from abc import ABC, abstractmethod
class Device:
    @abstractmethod
    def turn_on(self):
        pass

    @abstractmethod
    def turn_off(self):
        pass

    @abstractmethod
    def is_on(self):
        pass

    @abstractmethod
    def get_volume(self):
        pass

    @abstractmethod
    def set_volume(self, volume):
        pass

class TV(Device):
    def __init__(self):
        self._is_on = False
        self._volume = 50

    def turn_on(self):
        self._is_on = True
        print("TV is turned on.")

    def turn_off(self):
        self._is_on = False
        print("TV is turned off.")

    def is_on(self):
        return self._is_on

    def get_volume(self):
        return self._volume

    def set_volume(self, volume):
        if 0 <= volume <= 100:
            self._volume = volume
            print(f"TV volume set to {self._volume}.")
        else:
            print("Volume must be between 0 and 100.")

class Radio(Device):
    def __init__(self):
        self._is_on = False
        self._volume = 30

    def turn_on(self):
        self._is_on = True
        print("Radio is turned on.")

    def turn_off(self):
        self._is_on = False
        print("Radio is turned off.")

    def is_on(self):
        return self._is_on

    def get_volume(self):
        return self._volume

    def set_volume(self, volume):
        if 0 <= volume <= 100:
            self._volume = volume
            print(f"Radio volume set to {self._volume}.")
        else:
            print("Volume must be between 0 and 100.")
        

class Remote(ABC):
    def __init__(self, device):
        self.device = device

    def toggle_button(self):
        if self.device.is_on():
            self.device.turn_off()
        else:
            self.device.turn_on()

    def volume_up(self):
        self.device.set_volume(self.device.get_volume() + 10)

    def volume_down(self):
        self.device.set_volume(self.device.get_volume() - 10)

class BasicRemote(Remote):
    def __init__(self, device):
        super().__init__(device)

class AdvancedRemote(Remote):
    def __init__(self, device):
        super().__init__(device)

    def mute(self):
        self.device.set_volume(0)


def main():
    print("Testing TV with Basic Remote:")
    tv = TV()
    basic_remote = BasicRemote(tv)
    basic_remote.toggle_button()  # Turn on the TV
    basic_remote.volume_up()       # Increase volume
    basic_remote.volume_down()     # Decrease volume

    print("\nTesting Radio with Advanced Remote:")
    radio = Radio()
    advanced_remote = AdvancedRemote(radio)
    advanced_remote.toggle_button()  # Turn on the Radio
    advanced_remote.volume_up()       # Increase volume
    advanced_remote.volume_down()     # Decrease volume
    advanced_remote.mute()            # Mute the Radio

if __name__ == "__main__":
    main()
