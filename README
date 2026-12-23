# ShopSmart — Retail Store Inventory & Sales Management System

**Course:** UE26CS151A – Python for Computational Problem Solving  
**Institution:** Department of CSE (AIML), PES University  
**Event:** Hackathon Level 3 – Problem Statement 4  

## Overview

**ShopSmart** is a menu-driven Python command-line application that helps retail stores manage product inventory, process customer billing, monitor low-stock items, analyze sales performance, and store records persistently using CSV and JSON files.

The project is built using only standard Python concepts and built-in modules (`csv` and `json`) with zero external dependencies.

---

## Features

### A. Product Inventory Management
- Add new products with Product ID, Name, Category, Price, and Quantity (with duplicate ID and negative-value validation)
- Display all available products in a formatted table
- Search products by Product ID (exact) or Name (case-insensitive partial match)
- Update product quantity and price
- Identify low-stock products (`quantity < 10`)
- Display products filtered by category

### B. Sales Processing
- Capture customer details (name, phone number, and sale date)
- Generate unique sequential bill numbers (`BILL0001`, `BILL0002`, ...)
- Add multiple products to a single purchase
- Verify product availability and sufficient stock
- Automatically calculate subtotal, discount (`5%` on subtotals $\ge$ Rs. 1,000), tax (`5%` after discount), and final bill
- Deduct purchased quantities from inventory only after billing succeeds

### C. Sales Analytics
- Display the top 3 best-selling products (by units sold)
- Calculate total sales revenue
- Identify the product generating the highest revenue
- Calculate average bill amount (safely handles 0 sales)
- Display category-wise sales
- Identify low-stock products (`quantity < 10`)

### D. Reports & Data Management
- Automatically load previous inventory (`inventory.csv`) and sales (`sales.json`) records at startup
- Save product inventory to **CSV** (`inventory.csv`)
- Store sales transactions in **JSON** (`sales.json`)
- Generate date-specific daily sales reports (`DD-MM-YYYY`)
- Generate a complete summary text report (`ShopSmart_Report.txt`) containing:
  - Total number of products
  - Total sales revenue
  - Low-stock products
  - Top 3 best-selling products

---

## Concepts Used

- Variables, Input/Output, Conditionals, and Loops
- Lists and Dictionaries
- Functions and Menu-Driven Control Flow
- List Comprehensions and `lambda` Functions
- Exception Handling (`try` / `except`)
- File Handling (`csv`, `json`, and plain `.txt` files)

---

## Files

| File | Description |
| :--- | :--- |
| `DOC-20261223-WA0017.py` | Main standalone Python application |
| `inventory.csv` | Auto-generated file storing product inventory |
| `sales.json` | Auto-generated file storing sales bill history |
| `ShopSmart_Report.txt` | Auto-generated summary text report |

---

## How to Run

1. Make sure **Python 3** is installed on your system.
2. Open a terminal / Command Prompt in the project folder.
3. Run the script:

```bash
python "DOC-20261223-WA0017.py"
```

---

## Billing Rules (Configurable)

At the top of the script, you can adjust the default billing and stock thresholds if needed:

```python
LOW_STOCK_LIMIT = 10   # Alert threshold for low stock
DISCOUNT_RATE = 0.05   # 5% discount when subtotal >= Rs. 1000
TAX_RATE = 0.05        # 5% tax applied after discount
```

---

## License

Developed for academic purposes as part of the **UE26CS151A** Hackathon at PES University.
