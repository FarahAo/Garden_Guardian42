def input_temperature(temp_str: str) -> int:
    result = int(temp_str)
    return result


def test_temperature(data: str) -> None:
    print(f"Input data is '{data}'")
    try:
        result = input_temperature(data)
        if result >= 0 and result <= 40:
            print(f"Temperature is now {result}°C")
        elif result > 40:
            raise ValueError(f"{result}°C is too hot for plants (max 40°C)")
        elif result < 0:
            raise ValueError(f"{result} is too cold for plants (min 0°C)")
    except ValueError as x:
        print("Caught input_temperature error:", x)


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===")
    test_temperature("25")
    print()
    test_temperature("abc")
    print()
    test_temperature("100")
    print()
    test_temperature("-50")
    print()
    print("All tests completed - program didn’t crash!")
