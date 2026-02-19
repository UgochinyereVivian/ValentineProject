class Television:
    def __init__(self):
        self._is_on = False
        self._volume = 10
        self._channel = 1
        self._MIN_VOLUME = 0



    def turn_on(self):
        self._is_on = True

    def turn_off(self):
        self._is_on = False

    def volume_up(self):
        if self._is_on and self._volume < self._MAX_VOLUME:
            self._volume += 1

    def volume_down(self):
        if self._is_on and self._volume > self._MIN_VOLUME:
            self._volume -= 1

    def set_channel(self, ch):
        if self._is_on and ch > 0:
            self._channel = ch