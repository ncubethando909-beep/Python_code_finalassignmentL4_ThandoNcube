import json
from vehicle_types import Car, Motorcycle, Truck, Van, ElectricCar

def save_data(vehicles, filename='rentals.json'):
    try:
        with open(filename, 'w') as f:
            json.dump([v.to_dict() for v in vehicles], f, indent=4)
        print("\n[System] Data saved successfully.")
    except Exception as e:
        print(f"Save Error: {e}")

def load_data(filename='rentals.json'):
    try:
        with open(filename, 'r') as f:
            data = json.load(f)
            vehicles = []
            type_map = {'Car': Car, 'Motorcycle': Motorcycle, 'Truck': Truck, 'Van': Van, 'ElectricCar': ElectricCar}
            for item in data:
                v_class = type_map.get(item['type'])
                if v_class:
                    vehicles.append(v_class(item['brand'], item['rate'], item['license'], item['customer']))
            return vehicles
    except (FileNotFoundError, json.JSONDecodeError):
        return []