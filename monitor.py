from devices import Device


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

    def needing_attention(self):
        # TODO: complete filtering
        return [device for device in self.devices if device.needs_attention()]

    def summary(self):
        return {
            "total": len(self.devices),
            "need_attention": len(self.needing_attention()),
        }
