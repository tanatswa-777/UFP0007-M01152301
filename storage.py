import json

from devices import Computer, Printer, Sensor


def save_devices(devices, path="devices.json"):
    data = []
    for device in devices:
        record = {
            "type": type(device).__name__,
            "name": device.name,
            "location": device.location,
            "mac_address": device.mac_address,
        }
        if isinstance(device, Sensor):
            record["temperature"] = device.temperature
        elif isinstance(device, Computer):
            record["online"] = device.online
        elif isinstance(device, Printer):
            record["toner"] = device.toner
        data.append(record)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


def load_devices(path="devices.json"):
    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        return []

    devices = []
    for record in data:
        device_type = record.get("type")
        name = record["name"]
        location = record["location"]
        mac_address = record.get("mac_address")

        if device_type == "Sensor":
            device = Sensor(name, location, record["temperature"], mac_address)
        elif device_type == "Computer":
            device = Computer(name, location, record["online"], mac_address)
        elif device_type == "Printer":
            device = Printer(name, location, record["toner"], mac_address)
        else:
            continue
        devices.append(device)
    return devices
