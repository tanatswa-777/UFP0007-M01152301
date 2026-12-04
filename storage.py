import json

from devices import Computer, Printer, Sensor

def save_devices(devices, path="devices.json"):
    data = []
    fields = {Sensor: "temperature", Computer: "online", Printer: "toner"}
    for device in devices:
        record = {
            "type": type(device).__name__,
            "name": device.name,
            "location": device.location,
            "mac_address": device.mac_address,
        }
        field = fields.get(type(device))
        if field:
            record[field] = getattr(device, field)
        data.append(record)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)

def load_devices(path="devices.json"):
    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        return []
    types = {"Sensor": (Sensor, "temperature"), "Computer": (Computer, "online"), "Printer": (Printer, "toner")}
    result = []
    for r in data:
        item = types.get(r.get("type"))
        if item:
            cls, field = item
            result.append(cls(r["name"], r["location"], r[field], r.get("mac_address")))
    return result
