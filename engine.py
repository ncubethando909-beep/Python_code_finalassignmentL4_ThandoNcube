from vehicle_types import Car, Motorcycle, Truck, Van, ElectricCar
from storage import save_data, load_data
import interface

class RentalManager:
    def __init__(self):
        self.fleet = load_data()
        self.menu_map = {'1': Car, '2': Motorcycle, '3': Truck, '4': Van, '5': ElectricCar}

    def run_system(self):
        while True:
            choice = interface.display_menu()
            if choice in self.menu_map:
                data = interface.get_rental_input()
                self.fleet.append(self.menu_map[choice](*data))
                print(f"Success: Added {data[3]}")
            elif choice == '6':
                interface.handle_search(self.fleet)
            elif choice == '7':
                save_data(self.fleet)
                print("Exiting...")
                break
            else:
                print("Invalid Choice.")