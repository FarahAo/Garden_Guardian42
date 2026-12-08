def garden_operations(op_num: int) -> None:
    if op_num == 0:
        result = int("abc")
    elif op_num == 1:
        x = 1 / 0
    elif op_num == 2:
        file = open("/non/existent/file")
    elif op_num == 3:
        y = "hello" + 1
    elif op_num == 4:
        z = 40 +2
    
def test_error_types() -> None:
    try:
        print("Testing operation 0...")
        garden_operations(0)
    except ValueError as x:
        print("Caught ValueError:",x)

    try:
        print("Testing operation 1...")
        garden_operations(1)
    except ZeroDivisionError as x:
        print("Caught ZeroDivisionError:",x)

    try:
        print("Testing operation 2...")
        garden_operations(2)
    except FileNotFoundError as x:
        print("Caught FileNotFoundError:",x)

    try:
        print("Testing operation 3...")
        garden_operations(3)
    except TypeError as x:
        print("Caught TypeError:",x)

    try:
        print("Testing operation 4...")
        garden_operations(4)
        print("Operation completed successfully")
    except  TypeError as x:
        print(x) 


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    test_error_types()
    print()
    print("All error types tested successfully!")

