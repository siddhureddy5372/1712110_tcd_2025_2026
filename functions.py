import csv

REQUIRED_FIELDS = ["brand", "model", "year", "ram", "storage", "battery", "price"]

def validate_phone(phone):
    for field in REQUIRED_FIELDS:
        if field not in phone:
            raise ValueError(f"Missing field '{field}' in data: {phone}")

    if not isinstance(phone["year"], int):
        raise TypeError(f"Year must be int: {phone}")

    if not isinstance(phone["ram"], int):
        raise TypeError(f"RAM must be int: {phone}")

    if not isinstance(phone["storage"], int):
        raise TypeError(f"Storage must be int: {phone}")

    if not isinstance(phone["battery"], int):
        raise TypeError(f"Battery must be int: {phone}")

    if not isinstance(phone["price"], (int, float)):
        raise TypeError(f"Price must be number: {phone}")


def build_grid(data):
    if not isinstance(data, list):
        raise TypeError("Input data must be a list")

    grid = []

    header = ["Brand", "Model", "Year", "RAM(GB)", "Storage(GB)", "Battery(mAh)", "Price($)"]
    grid.append(header)

    for phone in data:
        validate_phone(phone) 

        row = [
            phone["brand"],
            phone["model"],
            phone["year"],
            phone["ram"],
            phone["storage"],
            phone["battery"],
            phone["price"]
        ]

        grid.append(row)

    return grid


def grid_to_csv(grid, filename="smartphones.csv"):
    if not grid or not isinstance(grid, list):
        raise ValueError("Grid is empty or invalid")

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerows(grid)