import sys
from devices import Sensor, Computer, Printer
from monitor import DeviceMonitor
from storage import load_devices, save_devices

sys.dont_write_bytecode = True
devices = load_devices() or [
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
    name, location, mac = input("Name: "), input("Location: "), input("MAC address: ")
    if kind == "1":
        devices.append(Sensor(name, location, get_number("Temperature (C): "), mac))
    elif kind == "2":
        devices.append(Computer(name, location, input("Online? (y/n): ").lower() == "y", mac))
    else:
        devices.append(Printer(name, location, get_number("Toner (%): "), mac))
    print("Device added.")
    save_devices(devices)
def remove_device():
    list_devices(devices)
    number = get_number("Number to remove: ")
    if number.is_integer() and 1 <= number <= len(devices):
        devices.pop(int(number) - 1)
        print("Device removed.")
        save_devices(devices)
    else:
        print("Invalid number.")
def show_summary():
    summary = monitor.summary()
    print("\n--- Device Health Dashboard ---")
    print(f"Overall health: {summary['health']}%")
    print(f"Devices: {summary['total']} | Need attention: {summary['need_attention']}")
    print(f"Types: {summary['sensors']} sensors | {summary['computers']} computers | {summary['printers']} printers")
    if summary["computers"]:
        print(f"Computers: {summary['online']} online | {summary['offline']} offline")
    if summary["average_temperature"] is not None:
        print(f"Average sensor temperature: {summary['average_temperature']}C")
    if summary["average_toner"] is not None:
        print(f"Average printer toner: {summary['average_toner']}%")
def main():
    while True:
        print("\n--- Campus Device Monitor ---\n1. List all devices\n2. Show devices needing attention\n3. Add a device\n4. Remove a device\n5. Show summary\n6. Exit")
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
