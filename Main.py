import sys

sys.dont_write_bytecode = True  # stop Python creating __pycache__

from devices import Sensor, Computer, Printer
from monitor import DeviceMonitor
from storage import load_devices, save_devices

devices = load_devices()
if not devices:
    devices = [
        Sensor("Server Room Sensor", "Block A", 34),
        Computer("Lab PC 01", "Lab 2", False),
        Printer("Library Printer", "Library", 8),
        Printer("Office Printer", "Admin", 70),
    ]
monitor = DeviceMonitor(devices)


def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except (ValueError, EOFError):
            print("Please enter a number.")


def list_devices(items):
    if not items:
        print("No devices to show.")
        return
    for number, device in enumerate(items, 1):
        print(f"{number}. {device}")


def add_device():
    kind = input("Type (1=Sensor, 2=Computer, 3=Printer): ")
    if kind not in ("1", "2", "3"):
        print("Invalid type.")
        return
    name = input("Name: ")
    location = input("Location: ")
    mac_address = input("MAC address: ")
    if kind == "1":
        devices.append(Sensor(name, location, get_number("Temperature (C): "), mac_address))
    elif kind == "2":
        online = input("Online? (y/n): ").lower() == "y"
        devices.append(Computer(name, location, online, mac_address))
    else:
        devices.append(Printer(name, location, get_number("Toner (%): "), mac_address))
    print("Device added.")
    save_devices(devices)


def remove_device():
    list_devices(devices)
    number = get_number("Number to remove: ")
    if not number.is_integer():
        print("Invalid number.")
        return
    number = int(number)
    if 1 <= number <= len(devices):
        devices.pop(number - 1)
        print("Device removed.")
        save_devices(devices)
    else:
        print("Invalid number.")


def show_summary():
    total = len(devices)
    bad = len([d for d in devices if d.needs_attention()])
    print(f"Total devices: {total} | Need attention: {bad}")


def main():
    while True:
        print("\n--- Campus Device Monitor ---")
        print("1. List all devices")
        print("2. Show devices needing attention")
        print("3. Add a device")
        print("4. Remove a device")
        print("5. Show summary")
        print("6. Exit")
        choice = input("Choose: ")

        if choice == "1":
            list_devices(devices)
        elif choice == "2":
            list_devices([d for d in devices if d.needs_attention()])
        elif choice == "3":
            add_device()
        elif choice == "4":
            remove_device()
        elif choice == "5":
            show_summary()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
