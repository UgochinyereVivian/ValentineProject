import unittest
from television.tv import *
class TestTelevision(unittest.TestCase):


    def test_power_state_transition_from_off_to_on(self):
        tv = Television()

        tv.turn_off()
        self.assertTrue(tv.turn_off())

        tv.turn_on()
        self.assertTrue(tv.is_on())




    def test_volume_increases_only_when_on(self):
        tv = Television()
        tv.turn_on()
        self.assertTrue(tv.is_on())

        old_volume = 10
        self.assertEqual(old_volume, tv.get_volume())

        tv.increase_volume()
        self.assertEqual(tv.get_volume(), old_volume + 1)

    def test_volume_cannot_exceed_maximum(self):
        tv = Television()
        tv.turn_on()

        while tv.get_volume() < Television._MAX_VOLUME:
            tv.increase_volume()

        with self.assertRaises(ValueError):
            tv.increase_volume()

    def test_volume_change_fails_when_off(self):
        tv = Television()
        with self.assertRaises(RuntimeError):
            tv.increase_volume()

    def test_valid_channel_change(self):
        tv = Television()
        tv.turn_on()

        tv.set_channel(50)
        self.assertEqual(tv.get_channel(), 50)

    def test_invalid_channel_range(self):
        tv = Television()
        tv.turn_on()

        with self.assertRaises(ValueError):
            tv.set_channel(1000)

    def test_channel_change_fails_when_off(self):
        tv = Television()
        with self.assertRaises(RuntimeError):
            tv.set_channel(5)


if __name__ == "__main__":
    unittest.main()