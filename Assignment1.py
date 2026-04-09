# ==========================================
# AUTHOR: Romuald Revayi Revayi
# STUDENT ID: PG255188H
# EMAIL: pg255188h@cuz.ac.zw
# STATUS: Final Submission / Commit
# DESCRIPTION: Implemented vehicle hierarchy, drone simulation,
#              dictionary lookup, and polymorphism tests.
# NOTE FOR GIT COMMIT: Use format "Name <email>"
# e.g., --author="Romuald Revayi Revayi <pg255188h@cuz.ac.zw>"
# ==========================================

import json
import sys
from abc import ABC, abstractmethod


# ==========================================
# Question 1: Simple Class Hierarchy
# ==========================================

class Vehicle:
    def move(self):
        return "The vehicle moves in a general way."


class Car(Vehicle):
    def move(self):
        return "The car drives on four wheels."


class Bike(Vehicle):
    def move(self):
        return "The bike pedals along the path."


# ==========================================
# Question 2: Drone Simulation Engine
# ==========================================

class Drone(ABC):
    def __init__(self, battery_level, temperature):
        # Encapsulation: Private and protected attributes
        self.__battery_level = battery_level  # Private
        self._internal_temperature = temperature  # Protected

    @property
    def battery_level(self):
        """Read-only access to battery level."""
        return self.__battery_level

    @abstractmethod
    def maps(self, destination):
        """Abstract method to be implemented by subclasses."""
        pass

    def update_battery(self, consumption):
        """Concrete method to update battery."""
        self.__battery_level -= consumption
        print(f"Battery updated. Current level: {self.__battery_level}%")


class DeliveryDrone(Drone):
    def __init__(self, battery_level, temperature, sensors=None):
        super().__init__(battery_level, temperature)
        # Dependency Injection for modular sensors
        self.sensors = sensors if sensors else []

    def maps(self, destination):
        """Overriding navigation logic."""
        sensor_names = [type(s).__name__ for s in self.sensors]
        return f"Navigating to {destination} using sensors: {sensor_names}"

    def save_state(self, filename):
        """Serialize state to JSON."""
        state = {
            "battery": self.battery_level,
            "temp": self._internal_temperature
        }
        with open(filename, 'w') as f:
            json.dump(state, f)

    @classmethod
    def reboot(cls, filename):
        """Reboot by loading state from JSON."""
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
            print("System rebooting from file...")
            return cls(data['battery'], data['temp'])
        except FileNotFoundError:
            print("Error: Reboot file not found. Starting fresh.")
            return cls(100, 25)


# Example sensor classes for injection
class GPS: pass


class Lidar: pass


# ==========================================
# Question 3: Case-Insensitive Substring Lookup
# ==========================================

def lookup(dictionary, search_term):
    search_term = search_term.lower()
    matches = []

    for key, value in dictionary.items():
        if search_term in key.lower():
            matches.append((key, value))

    if not matches:
        raise KeyError("search term not found")
    if len(matches) > 1:
        raise KeyError("multiple keys found")

    return matches[0]  # Returns (key, value)


# ==========================================
# Question 4: Duck Typing / Interfaces
# ==========================================

class Dog:
    @staticmethod
    def make_sound():
        return "Woof!"


class Cat:
    @staticmethod
    def make_sound():
        return "Meow!"


def process_sound(sound_object):
    """Works with any object that has a make_sound method."""
    print(f"The animal says: {sound_object.make_sound()}")


# ==========================================
# Question 5: Polymorphism in Lists
# ==========================================

class SmartDevice:
    def reset(self):
        print("Resetting generic smart device...")


class SmartLight(SmartDevice):
    def reset(self):
        print("Resetting Smart Light: Calibrating brightness to 100%...")


def reset_all_devices(devices_list):
    for device in devices_list:
        device.reset()


# ==========================================
# Demonstration (Execution with Menu)
# ==========================================

def run_test(choice):
    """Helper to run specific tests based on choice."""
    if choice == "1":
        print("\n--- Q1: Vehicle Hierarchy Test ---")
        vehicles = [Vehicle(), Car(), Bike()]
        for v in vehicles:
            print(f"{type(v).__name__}: {v.move()}")

    elif choice == "2":
        print("\n--- Q2: Drone Simulation Test ---")
        my_sensors = [GPS(), Lidar()]
        drone = DeliveryDrone(battery_level=100, temperature=25, sensors=my_sensors)
        print(drone.maps("Downtown Warehouse"))
        drone.update_battery(15)
        drone.save_state("drone_state.json")
        new_drone = DeliveryDrone.reboot("drone_state.json")
        print(f"Rebooted drone battery: {new_drone.battery_level}%")

    elif choice == "3":
        print("\n--- Q3: Lookup Test ---")
        fruits = {"apple": 1, "banana": 2, "strawberry": 3}
        # In case input() fails, we use a default for demo
        try:
            term = input("Enter search term (try 'NANA' or 'berry'): ")
        except EOFError:
            term = "NANA"
            print(f"Non-interactive mode: Using default term '{term}'")

        try:
            result = lookup(fruits, term)
            print(f"Match found: {result}")
        except KeyError as e:
            print(f"Error: {str(e)}")

    elif choice == "4":
        print("\n--- Q4: Duck Typing Test ---")
        animals = [Dog(), Cat()]
        for a in animals:
            process_sound(a)

    elif choice == "5":
        print("\n--- Q5: Polymorphism Reset Test ---")
        devices = [SmartDevice(), SmartLight(), SmartDevice()]
        reset_all_devices(devices)


def main():
    while True:
        print("\n" + "=" * 30)
        print(" PYTHON ASSIGNMENT 1 MENU")
        print("=" * 30)
        print("1. Test Question 1 (Vehicle Hierarchy)")
        print("2. Test Question 2 (Drone Simulation)")
        print("3. Test Question 3 (Case-Insensitive Lookup)")
        print("4. Test Question 4 (Duck Typing Sound)")
        print("5. Test Question 5 (Polymorphism Reset)")
        print("0. Exit")

        try:
            choice = input("\nEnter choice (0-5): ")
            if choice == "0":
                print("Exiting program. Goodbye!")
                break
            elif choice in ["1", "2", "3", "4", "5"]:
                run_test(choice)
            else:
                print("Invalid selection. Please try again.")
        except EOFError:
            print("\n[System] EOF detected. Running full suite for verification:")
            for i in range(1, 6):2
