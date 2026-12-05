import unittest
import os
import tempfile
from unittest.mock import patch
from devices import Computer, Printer, Sensor
from monitor import DeviceMonitor
from storage import load_devices, save_devices

class TestDeviceAttention(unittest.TestCase):
    def test_hot_sensor(self):
        sensor = Sensor("Server Room", "Block A", 34)
        self.assertTrue(sensor.needs_attention())
    def test_offline_computer(self):
        computer = Computer("Lab PC", "Lab 2", False)
        self.assertTrue(computer.needs_attention())
    def test_low_toner_printer(self):
        printer = Printer("Library Printer", "Library", 8)
        self.assertEqual(printer.status(), "LOW TONER: 8%")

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

class TestMonitor(unittest.TestCase):
    def test_add_remove_and_summary(self):
        monitor = DeviceMonitor()
        sensor = Sensor("Sensor", "Block A", 35)
        computer = Computer("Computer", "Lab", True)
        monitor.add(sensor)
        monitor.add(computer)
        self.assertEqual(monitor.needing_attention(), [sensor])
        summary = monitor.summary()
        self.assertEqual(summary["total"], 2)
        self.assertEqual(summary["need_attention"], 1)
        self.assertEqual(summary["health"], 50.0)
        self.assertEqual(summary["sensors"], 1)
        self.assertEqual(summary["computers"], 1)
        self.assertEqual(summary["online"], 1)
        self.assertEqual(summary["average_temperature"], 35.0)
        self.assertIs(monitor.remove(0), sensor)
        self.assertEqual(monitor.devices, [computer])

class TestStorage(unittest.TestCase):
    def test_save_and_load_preserve_device_types_and_fields(self):
        devices = [
            Sensor("Sensor", "Block A", 34, "00:11:22:33:44:55"),
            Computer("Computer", "Lab", False, "00:11:22:33:44:66"),
            Printer("Printer", "Library", 8, "00:11:22:33:44:77"),
        ]
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "devices.json")
            save_devices(devices, path)
            loaded = load_devices(path)
            self.assertEqual([type(device) for device in loaded], [Sensor, Computer, Printer])
            self.assertEqual(loaded[0].temperature, 34)
            self.assertFalse(loaded[1].online)
            self.assertEqual(loaded[2].toner, 8)
            self.assertEqual(loaded[0].mac_address, "00:11:22:33:44:55")
