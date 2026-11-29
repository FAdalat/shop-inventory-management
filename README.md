# 📦 Shop Inventory Management System

### A Python-powered inventory manager built with SQLAlchemy and SQLite

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![CLI](https://img.shields.io/badge/Interface-CLI-343A40?style=for-the-badge&logo=windows-terminal&logoColor=white)

**Add products · Track stock · Record sales · Review inventory
activity**

[Features](#-features) · [Getting Started](#-getting-started) ·
[Usage](#-available-operations) · [Database](#-database-design) ·
[Roadmap](#-planned-improvements)
:::

------------------------------------------------------------------------

## 🧭 About the Project

Shop Inventory Management System is a command-line application for
managing a shop's product inventory.

It uses **Python** for application logic, **SQLAlchemy** to interact
with the database, and **SQLite** to store product information and stock
activity locally.

The project was built as a practical exercise in Python, Object-Oriented
Programming, relational databases, ORM usage, and persistent data
management.

> \[!NOTE\] This is a learning project. It is designed to practise core
> software-engineering concepts, not to serve as a production-ready
> point-of-sale or accounting system.

## ✨ Features

  ------------------------------------------------------------------------
                               Feature               What it does
  ---------------------------- --------------------- ---------------------
               ➕              **Add products**      Register products
                                                     with a unique SKU,
                                                     name, brand, price,
                                                     and starting
                                                     quantity.

               📋              **View inventory**    Display the current
                                                     product list in a
                                                     formatted table.

               📝              **Update products**   Change a product's
                                                     SKU, name, brand,
                                                     unit price, or
                                                     quantity.

               🛒              **Sell products**     Record a sale and
                                                     decrease available
                                                     stock after checking
                                                     the quantity.

               🧾              **Activity history**  Review recorded stock
                                                     actions, including
                                                     `BUY`, `SELL`, and
                                                     `ADJUST`.

               🗑️              **Delete out-of-stock Remove products whose
                               products**            current quantity is
                                                     zero, after
                                                     confirmation.

               💾              **Persistent          Keep product and
                               storage**             action records in a
                                                     local SQLite
                                                     database.

               🛡️              **Input validation**  Validate numeric
                                                     values and prevent
                                                     negative prices or
                                                     quantities in the
                                                     relevant operations.
  ------------------------------------------------------------------------

## 🖥️ How It Works

``` mermaid
flowchart TD
    A([Start application]) --> B[Display main menu]
    B --> C{Choose operation}
    C -->|Add| D[Create product]
    C -->|Stock| E[Display inventory]
    C -->|Actions| F[Display action history]
    C -->|Update| G[Update product]
    C -->|Sell| H[Check available stock]
    H --> I{Enough stock?}
    I -->|Yes| J[Decrease quantity and record SELL]
    I -->|No| K[Show insufficient stock]
    C -->|Delete out-of-stock| L[Ask for confirmation]
    L --> M[Delete products with quantity zero]
    D --> N[(shop.db)]
    E --> N
    F --> N
    G --> N
    J --> N
    M --> N
    K --> B
    N --> B
    B -->|Exit| Z([Close application])
```

## 🧰 Tech Stack

  -----------------------------------------------------------------------
  Technology                          Role in this project
  ----------------------------------- -----------------------------------
  **Python**                          Main programming language

  **SQLAlchemy ORM**                  Defines database models and
                                      performs database operations

  **SQLite**                          Local relational database

  **Tabulate**                        Formats database results as
                                      readable terminal tables
  -----------------------------------------------------------------------

## 🚀 Getting Started

### Prerequisites

-   Python 3.10 or newer
-   pip
-   A terminal or code editor (VS Code recommended)

### 1. Clone the repository

``` bash
git clone https://github.com/FAdalat/shop-inventory-management.git
cd shop-inventory-management
```

### 2. Create a virtual environment

**Windows --- PowerShell**

``` powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

``` bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

``` bash
python -m pip install sqlalchemy tabulate
```

### 4. Run the application

``` bash
python main.py
```

The SQLite database file `shop.db` is created automatically when the
application starts, if it does not already exist.

## 🎮 Available Operations

  -----------------------------------------------------------------------
  Menu option                         Description
  ----------------------------------- -----------------------------------
  `Add`                               Add a new product

  `Stock`                             Display all products and current
                                      quantities

  `Actions`                           Display the recorded stock-action
                                      history

  `Sell`                              Sell a specified quantity of a
                                      product

  `Update`                            Update product information or
                                      quantity

  `Delete out-of-stock`               Delete products with zero stock
                                      after confirmation

  `Exit`                              Close the application
  -----------------------------------------------------------------------

### Example: Adding a product

``` text
========== INVENTORY MANAGEMENT ==========

Stock
Actions
Add
Sell
Update
Delete out-of-stock
Exit

Choose an operation: add

Enter SKU: KB-001
Enter product name: Mechanical Keyboard
Enter product brand: Keychron
Enter unit price: 89.99
Enter quantity: 15

Product Mechanical Keyboard added successfully.
```

### Example: Selling a product

``` text
Choose an operation: sell

Enter SKU to sell product: KB-001
Current Quantity: 15
Enter quantity to sell: 3

Sold 3 units of Mechanical Keyboard.
```

After the sale, the product quantity is reduced and a `SELL` action is
recorded.

## 🗄️ Database Design

The current version uses two SQLAlchemy models.

``` mermaid
erDiagram
    PRODUCT {
        string sku PK
        string name
        string brand
        float unit_price
        integer quantity
    }

    ACTIONS {
        integer id PK
        string sku
        integer quantity
        string action_date
        string action_type
    }

    PRODUCT ||--o{ ACTIONS : "logical SKU reference"
```

### `products`

Stores the current product information.

  Column         Type      Description
  -------------- --------- ------------------------------------
  `sku`          String    Product identifier and primary key
  `name`         String    Product name
  `brand`        String    Product brand
  `unit_price`   Float     Current unit price
  `quantity`     Integer   Current stock quantity

### `actions`

Stores stock-related activity.

  Column          Type      Description
  --------------- --------- -------------------------------------
  `id`            Integer   Auto-incrementing action identifier
  `sku`           String    SKU associated with the action
  `quantity`      Integer   Quantity involved in the action
  `action_date`   String    Timestamp generated by SQLite
  `action_type`   String    Action category

### Action types used

  -----------------------------------------------------------------------
  Action type                         Meaning
  ----------------------------------- -----------------------------------
  `BUY`                               Starting stock recorded when a
                                      product is added with a positive
                                      quantity

  `SELL`                              Quantity sold and deducted from
                                      stock

  `ADJUST`                            Manual quantity adjustment made
                                      through the update operation
  -----------------------------------------------------------------------

> \[!IMPORTANT\] In the current implementation, `actions.sku` is stored
> as a regular string rather than a database-enforced foreign key.
> Deleting a zero-stock product does not automatically delete or
> preserve its related action records through a relational constraint.
> Review this behaviour before using the database for important records.

## 📁 Project Structure

``` text
shop-inventory-management/
│
├── main.py          # Models, database operations, and CLI
├── shop.db          # SQLite database (created automatically)
├── README.md        # Project documentation
```

The current implementation keeps the application in one Python file.
Separating models, database configuration, business logic, and the CLI
is a planned refactoring task.

## 🧪 Current Scope & Limitations

The current version supports the core inventory workflow, but some
engineering improvements are still planned:

-   Automated tests with `pytest` are not yet included.
-   Product and action models do not yet use a database-enforced
    foreign-key relationship.
-   Product deletion can leave action records referring to a deleted
    SKU.
-   The application uses floating-point values for prices; decimal-safe
    monetary storage is preferable for financial accuracy.
-   Database failure handling and rollback behaviour can be
    strengthened.
-   The application is designed for local, single-user command-line use.

These limitations are documented intentionally so the project scope is
clear.

## 🛣️ Planned Improvements

-   [ ] Add automated tests with `pytest`.
-   [ ] Add proper foreign keys and SQLAlchemy relationships.
-   [ ] Improve transaction and database-error handling.
-   [ ] Preserve historical records when products are removed or
    archived.
-   [ ] Add product search by SKU and name.
-   [ ] Add low-stock alerts and reorder thresholds.
-   [ ] Add inventory valuation and sales summaries.
-   [ ] Separate the code into models, database, services, and CLI
    modules.
-   [ ] Use decimal-safe storage for prices.
-   [ ] Add a more detailed reporting interface.

## 🧠 Concepts Practised

-   Python functions, loops, conditionals, and exception handling
-   Classes and SQLAlchemy declarative models
-   CRUD operations
-   SQLite and relational database fundamentals
-   ORM sessions and commits
-   Input validation
-   Inventory state management
-   Basic transaction handling
-   Git-based project development

## 👨‍💻 Author

**Adalat Farajov**\
Artificial Intelligence Systems student at Vilnius Tech

This project is part of a hands-on software development roadmap focused
on strengthening programming, database, and AI engineering foundations.

------------------------------------------------------------------------


**Built with Python 🐍 and a lot of debugging.**

`<sub>`If you find an issue or have an improvement idea, feel
free to open an issue or submit a pull request.`</sub>`
:::
