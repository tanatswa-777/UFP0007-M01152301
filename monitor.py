from devices import Computer, Device, Printer, Sensor

class DeviceMonitor:
    def __init__(self, devices=None):
        self.devices = devices if devices is not None else []
    def add(self, device):
        if not isinstance(device, Device):
            raise TypeError("device must be a Device")
        self.devices.append(device)
    def remove(self, number):
        if isinstance(number, bool) or not isinstance(number, int):
            raise TypeError("number must be an integer")
        if number < 0 or number >= len(self.devices):
            raise IndexError("device number out of range")
        return self.devices.pop(number)
    def needing_attention(self): return [d for d in self.devices if d.needs_attention()]
    def summary(self):
        total = len(self.devices)
        attention = len(self.needing_attention())
        sensors = [d for d in self.devices if isinstance(d, Sensor)]
        computers = [d for d in self.devices if isinstance(d, Computer)]
        printers = [d for d in self.devices if isinstance(d, Printer)]
        return {
            "total": total,
            "need_attention": attention,
            "health": round((total - attention) / total * 100, 1) if total else 100.0,
            "sensors": len(sensors),
            "computers": len(computers),
            "printers": len(printers),
            "online": sum(d.online for d in computers),
            "offline": sum(not d.online for d in computers),
            "average_temperature": round(sum(d.temperature for d in sensors) / len(sensors), 1) if sensors else None,
            "average_toner": round(sum(d.toner for d in printers) / len(printers), 1) if printers else None,
        }
