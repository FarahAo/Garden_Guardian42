class GardenError(Exception):
    def __init__(self, message: str = "Unknown plant error",
                 message2: str = "Unknown plant error"):
        Exception.__init__(self, message, message2)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error"):
        Exception.__init__(self, message)


def water_plant(plant_name: str) -> None:
    if plant_name == plant_name.capitalize():
        print(f"Watering {plant_name}: [OK]")
    else:
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")


def test_watering_system(validity: bool) -> None:
    if validity:
        try:
            print("Opening watering system")
            water_plant("Tomato")
            water_plant("Lettuce")
            water_plant("Carrots")
        except PlantError as plant:
            print("Caught PlantError:", plant)
            print(".. ending tests and returning to main")
        finally:
            print("Closing watering system")

    else:
        try:
            print("Opening watering system")
            water_plant("Tomato")
            water_plant("lettuce")
        except PlantError as plant:
            print("Caught PlantError:", plant)
            print(".. ending tests and returning to main")
        finally:
            print("Closing watering system")


if __name__ == "__main__":
    print("=== Garden Watering System ===")
    print()
    print("Testing valid plants...")
    test_watering_system(True)
    print()
    print("Testing invalid plants...")
    test_watering_system(False)
    print()
    print("Cleanup always happens, even with errors!")
