import unittest
from unittest.mock import patch

from devices import Computer, Printer, Sensor


class TestDeviceAttention(unittest.TestCase):
    def test_hot_sensor(self):
        sensor = Sensor("Server Room", "Block A", 34)
        self.assertFalse(sensor.needs_attention())

    def test_offline_computer(self):
        computer = Computer("Lab PC", "Lab 2", False)
        self.assertTrue(computer.needs_attention())

    def test_low_toner_printer(self):
        printer = Printer("Library Printer", "Library", 8)
        self.assertEqual(printer.status(), "Toner 8%")

    # TODO: add normal cases and test all details


class TestDeviceMacAddress(unittest.TestCase):
    def test_mac_address_is_stored_and_shown_for_each_device_type(self):
        devices = [
            (Sensor("Sensor", "Block A", 20, "00:11:22:33:44:55"), "00:11:22:33:44:55"),
            (Computer("Computer", "Lab 2", True, "00:11:22:33:44:66"), "00:11:22:33:44:66"),
            (Printer("Printer", "Library", 70, "00:11:22:33:44:77"), "00:11:22:33:44:77"),
        ]

        for device, mac_address in devices:
            with self.subTest(device=device.name):
                self.assertEqual(device.mac_address, mac_address)
                with patch.object(device, "status", return_value="OK"):
                    self.assertIn(f"MAC: {mac_address}", str(device))

    def test_mac_address_is_optional_for_existing_devices(self):
        computer = Computer("Lab PC", "Lab 2", True)

        self.assertIsNone(computer.mac_address)
        self.assertEqual(str(computer), "Lab PC (Lab 2) - Online")
