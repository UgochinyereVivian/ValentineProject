class Television:
    _MIN_VOLUME = 0
    _MAX_VOLUME = 100
    _MIN_CHANNEL = 1
    _MAX_CHANNEL = 100

    def __init__(self):
        self._is_on = False
        self._volume = 10
        self._channel = 1


    def turn_on(self):
        self._is_on = True

    def turn_off(self):
        self._is_on = False

    def is_on(self):
        return self._is_on

    def increase_volume(self):
        if not self._is_on:
            raise RuntimeError("Cannot change volume when TV is off")
        if self._volume >= self._MAX_VOLUME:
            raise ValueError("Volume already at maximum")
        self._volume += 1

    def decrease_volume(self):
        if not self._is_on:
            raise RuntimeError("Cannot change volume when TV is off")
        if self._volume <= self._MIN_VOLUME:
            raise ValueError("Volume already at minimum")
        self._volume -= 1

    def get_volume(self):
        return self._volume

   
    def set_channel(self, channel):
        if not self._is_on:
            raise RuntimeError("Cannot change channel when TV is off")
        if not isinstance(channel, int):
            raise TypeError("Channel must be an integer")
        if channel < self._MIN_CHANNEL or channel > self._MAX_CHANNEL:
            raise ValueError("Channel out of range")
        self._channel = channel

    def get_channel(self):
        return self._channel