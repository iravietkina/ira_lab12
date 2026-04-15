class Television:
    min_volume = 0
    max_volume = 2
    min_channel = 0
    max_channel = 3

    def __init__(self) -> None:
        """"Sets up the TV with default values."""
        self.__status = False
        self.__muted = False
        self.__volume = Television.min_volume
        self.__channel = Television.min_channel

    def power(self) -> None:
        """Turns the TV on and off."""
        self.__status = not self.__status

    def mute(self) -> None:
        """Mutes or unmutes the TV when it is on. Does nothing if the TV is off."""
        if self.__status:
            self.__muted = not self.__muted

    def channel_up(self) -> None:
        """Up 1 channel when the TV is one. Wraps back to 1st channel.if already at max"""
        if self.__status:
            if self.__channel >= Television.max_channel:
                self.__channel = Television.min_channel
            else:
                self.__channel += 1

    def channel_down(self) -> None:
        """"Down 1 channel when the TV is one. Wraps back to 1st channel if already at min"""
        if self.__status:
            if self.__channel <= Television.min_channel:
                self.__channel = Television.max_channel
            else:
                self.__channel -= 1


    def volume_up(self) -> None:
        """"Increases the volume by 1 when the TV is on. Unmutes the TV if it was muted.Stays at max if already at max."""
        if self.__status:
            if self.__muted:
                self.__muted = False

            if self.__volume < Television.max_volume:
                self.__volume += 1



    def volume_down(self) -> None:
        """"Decreases the volume by one whe the TV is on. Unmutes the TV if it was muted. Stays at min if it already was there"""
        if self.__status:
            if self.__muted:
                self.__muted = False
            if self.__volume > Television.min_volume:
                self.__volume -= 1


    def __str__(self) -> str:
        """"Returns the string representation of the TV status, channel and volume."""
        volume_display = Television.min_volume if self.__muted else self.__volume

        return f"Power = {self.__status}, Channel = {self.__channel}, Volume = {volume_display}"

        


