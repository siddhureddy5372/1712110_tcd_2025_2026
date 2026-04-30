# 1712110_tcd_2025_2026

## Description

This project constructs a grid-based dataset of smartphone specifications and converts it into a CSV file using Python.
The system validates input data, transforms it into a structured grid (2D table), and exports it safely while handling possible errors.

---

## Dataset Structure

Each smartphone entry contains the following attributes:

* Brand
* Model
* Year
* RAM (GB)
* Storage (GB)
* Battery (mAh)
* Price ($)

---

## Project Workflow

1. **Data Collection**
   Raw data is defined as a list of dictionaries.

2. **Validation**
   Each smartphone entry is validated to ensure:

   * All required fields are present
   * Data types are correct

3. **Grid Construction**
   The validated data is transformed into a 2D grid (rows and columns).

4. **CSV Export**
   The grid is exported into a `.csv` file using Python’s CSV module.

---

## Error Handling

* Invalid data entries raise exceptions (ValueError, TypeError)
* Errors are handled in the main execution file
* This ensures data integrity and improves code reliability

---

## Project Structure

The project is organized into multiple files to improve modularity and code reuse:

* `functions.py` → contains all core functions (validation, grid construction, CSV export)
* `main.py` → handles execution and error handling

---

## Technologies Used

* Python
* CSV module

---

## How to Run

1. Ensure Python is installed
2. Run the main script:

```bash
python main.py
```

3. Output:

* A file named `smartphones.csv` will be generated

---

## Author

Siddhu Prodduturi
