from functions import build_grid,grid_to_csv
from dataset import raw_data



try:
    # Using imported def from "functions.py"
    grid = build_grid(raw_data)
    # Using imported def from "functions.py"
    grid_to_csv(grid)

    # Instruct user success
    print("CSV file created successfully!")

except ValueError as ve:
    print(f"Data error: {ve}")

except TypeError as te:
    print(f"Type error: {te}")

except Exception as e:
    print(f"Unexpected error: {e}")