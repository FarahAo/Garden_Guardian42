class GardenError(Exception):
    def __init__(self, message: str = "Unknown plant error",
                 message2: str = "Unknown plant error"):
        Exception.__init__(self, message, message2)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error"):
        GardenError.__init__(self, message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown plant error"):
        GardenError.__init__(self, message)


def check_plant(days: int) -> None:
    if days >= 2:
        raise PlantError("The tomato plant is wilting!")


def check_water(liters: int) -> None:
    if liters <= 5:
        raise WaterError("Not enough water in the tank!")


def check_garden(days: int, liters: int) -> None:
    if days >= 2 and liters <= 5:
        raise GardenError("The tomato plant is wilting!",
                          "Not enough water in the tank!")


def testing_errors() -> None:
    try:
        print("Testing PlantError...")
        check_plant(2)
    except PlantError as plant:
        print("Caught PlantError:", plant.args[0])
        print()

    try:
        print("Testing WaterError...")
        check_water(4)
    except WaterError as water:
        print("Caught WaterError:", water.args[0])
        print()

    try:
        print("Testing catching all garden errors...")
        check_garden(2, 4)
    except GardenError as garden:
        print("Caught GardenError:", garden.args[0])
        print("Caught GardenError:", garden.args[1])
        print()


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===")
    print()
    testing_errors()
    print()
    print("All custom error types work correctly!")
