import pytest
from television import Television

class TestInit:
    def test_initial_state(self):
        tv = Television()
        assert str(tv) == "Power = False, Channel = 0, Volume = 0"

class TestPower:
    def test_power_on(self):
        tv = Television()
        tv.power()
        assert str(tv) == "Power = True, Channel = 0, Volume = 0"

    def test_power_off(self):
        tv = Television()
        tv.power()
        tv.power()
        assert str(tv) == "Power = False, Channel = 0, Volume = 0"

class TestMute:
    def test_mute_when_on_with_volume(self):
        tv = Television()
        tv.power()
        tv.volume_up()
        tv.mute()
        assert str(tv) == "Power = True, Channel = 0, Volume = 0"

    def test_unmute_when_on(self):
        tv = Television()
        tv.power()
        tv.volume_up()
        tv.mute()
        tv.mute()
        assert str(tv) == "Power = True, Channel = 0, Volume = 1"

    def test_unmute_when_off(self):
        tv = Television()
        tv.mute()
        assert str(tv) == "Power = False, Channel = 0, Volume = 0"

class TestChannelUp:
    def test_channel_up_when_off(self):
        tv = Television()
        tv.channel_up()
        assert str(tv) == "Power = False, Channel = 0, Volume = 0"

    def test_channel_up_when_on(self):
        tv = Television()
        tv.power()
        tv.channel_up()
        assert str(tv) == "Power = True, Channel = 1, Volume = 0"

    def test_channel_up_wraps_around(self):
        tv = Television()
        tv.power()
        for _ in range(Television.max_channel + 1):
            tv.channel_up()
        assert str(tv) == "Power = True, Channel = 0, Volume = 0"


class TestVolumeUp:
    def test_volume_up_when_off(self):
        tv = Television()
        tv.volume_up()
        assert str(tv) == "Power = False, Channel = 0, Volume = 0"

    def test_volume_up_when_on(self):
        tv = Television()
        tv.power()
        tv.volume_up()
        assert str(tv) == "Power = True, Channel = 0, Volume = 1"

    def test_volume_up_when_muted(self):
        tv = Television()
        tv.power()
        tv.volume_up()
        tv.mute()
        tv.volume_up()
        assert str(tv) == "Power = True, Channel = 0, Volume = 2"

    def test_volume_up_past_max(self):
        tv = Television()
        tv.power()
        for _ in range(Television.max_volume + 2):
            tv.volume_up()
        assert str(tv) == "Power = True, Channel = 0, Volume = 2"

class TestVolumeDown:
    def test_volume_down_when_off(self):
        tv = Television()
        tv.volume_down()
        assert str(tv) == "Power = False, Channel = 0, Volume = 0"

    def test_volume_down_when_on(self):
        tv = Television()
        tv.power()
        tv.volume_up()
        tv.volume_up()
        tv.volume_down()
        assert str(tv) == "Power = True, Channel = 0, Volume = 1"

    def test_volume_down_when_muted(self):
        tv = Television()
        tv.power()
        tv.volume_up()
        tv.mute()
        tv.volume_down()
        assert str(tv) == "Power = True, Channel = 0, Volume = 0"

    def test_volume_down_past_min(self):
        tv = Television()
        tv.power()
        tv.volume_down()
        assert str(tv) == "Power = True, Channel = 0, Volume = 0"

