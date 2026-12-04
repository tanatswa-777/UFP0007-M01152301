class Device:
    """Parent class for all devices."""
    def __init__(self, name, location, mac_address=None):
        self.name = name
        self.location = location
        self.mac_address = mac_address
    def needs_attention(self): return False
    def status(self): return "OK"
    def details(self): return f"{self.name} is located in {self.location}"
    def __str__(self):
        device = f"{self.name} ({self.location}) - {self.status()}"
        return f"{device} - MAC: {self.mac_address}" if self.mac_address else device


class Sensor(Device):
    def __init__(self, name, location, temperature, mac_address=None):
        super().__init__(name, location, mac_address)
        self.temperature = temperature
    def needs_attention(self): return self.temperature > 30
    def status(self):
        return f"{'TOO HOT' if self.needs_attention() else 'Normal'}: {self.temperature}C"
    def details(self): return f"{self.name}: {self.temperature}C, limit 30C"


class Computer(Device):
    def __init__(self, name, location, online, mac_address=None):
        super().__init__(name, location, mac_address)
        self.online = online
    def needs_attention(self): return not self.online
    def status(self): return "Online" if self.online else "OFFLINE"


class Printer(Device):
    def __init__(self, name, location, toner, mac_address=None):
        super().__init__(name, location, mac_address)
        self.toner = toner
    def needs_attention(self): return self.toner < 15
    def status(self):
        return f"LOW TONER: {self.toner}%" if self.needs_attention() else f"Toner {self.toner}%"
