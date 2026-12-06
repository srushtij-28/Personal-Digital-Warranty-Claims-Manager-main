
# Digital Warranty Claims Manager

A Python command-line application to register products, manage warranty information, submit warranty claims, and track claim progress.

## Features

- Register products and serial numbers.
- Store purchase and warranty details.
- Automatically calculate warranty expiry dates.
- Identify active and expired warranties.
- Submit warranty claims.
- Track claim status and remarks.
- Search products and claims.
- Generate warranty reports.
- Store information using JSON files.

## Technologies Used

- Python 3
- JSON
- Object-Oriented Programming
- File Handling
- Exception Handling
- Date and Calendar Modules

## Project Structure

Digital_Warranty_Claims_Manager/
│
├── main.py
├── warranty_manager.py
├── storage.py
├── validators.py
├── data/
│   ├── products.json
│   └── claims.json
├── requirements.txt
├── .gitignore
└── README.md

## Installation

1. Install Python 3.10 or above.
2. Clone or download this repository.
3. Open the project folder in VS Code.
4. Run the application:

   python main.py

No external packages are required.

## How to Use

1. Register a product.
2. Enter its purchase date and warranty duration.
3. View active or expired warranties.
4. Submit a claim for an eligible product.
5. View submitted claims.
6. Update claim status and remarks.
7. Generate a warranty report.

## Claim Status

- Submitted
- Under Review
- Approved
- Rejected
- Completed

## Example

Product Name: Laptop
Brand: Dell
Serial Number: DELL12345
Purchase Date: 2026-06-01
Warranty Duration: 12 months

Calculated Warranty Expiry: 2027-06-01

## Data Storage

Product information:
data/products.json

Claim information:
data/claims.json

These files are created automatically when the application saves records. They are excluded from Git to help protect personal records.

## Future Improvements

- Add a Tkinter graphical interface.
- Generate warranty claim receipts.
- Export warranty reports to Excel.
- Add email reminders before expiry.
- Add product image uploads.
- Add administrator login.
- Add claim history for each product.

## Author

Python Developer

## License

Created for educational and learning purposes.
