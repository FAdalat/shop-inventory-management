
from sqlalchemy import create_engine, String, Integer, Float, delete, text, update
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.orm import Session

from tabulate import tabulate


engine = create_engine("sqlite:///shop.db")


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "products"

    sku: Mapped[str] = mapped_column(String, primary_key=True)
    name: Mapped[str] = mapped_column(String)
    brand: Mapped[str] = mapped_column(String)
    unit_price: Mapped[float] = mapped_column(Float)
    quantity: Mapped[int] = mapped_column(Integer)


class Actions(Base):
    __tablename__ = "actions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    sku: Mapped[str] = mapped_column(String)
    quantity: Mapped[int] = mapped_column(Integer)
    action_date: Mapped[str] = mapped_column(String)
    action_type: Mapped[str] = mapped_column(String)


Base.metadata.create_all(engine)


def get_nonempty_input(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty. Try again.")


def get_valid_input(prompt, data_type, minimum=None, allow_empty=False):
    while True:
        try:
            user_input = input(prompt).strip()

            if user_input == "":
                if allow_empty:
                    return None
                print("This field cannot be empty. Try again.")
                continue

            value = data_type(user_input)

            if minimum is not None and value < minimum:
                print(f"Value must be at least {minimum}. Try again.")
                continue

            return value

        except ValueError:
            print("Invalid input! Please enter a valid value.")


def add_product():
    try:
        while True:
            with Session(engine) as session:
                sku = get_nonempty_input("Enter SKU: ")

                existing_product = session.get(Product, sku)
                if existing_product:
                    print(f"Product with SKU {sku} already exists.")
                    continue

                name = get_nonempty_input("Enter product name: ")
                brand = get_nonempty_input("Enter product brand: ")
                unit_price = get_valid_input(
                    "Enter unit price: ", float, minimum=0
                )
                quantity = get_valid_input(
                    "Enter quantity: ", int, minimum=0
                )

                product = Product(
                    sku=sku,
                    name=name,
                    brand=brand,
                    unit_price=unit_price,
                    quantity=quantity
                )

                session.add(product)

                if quantity > 0:
                    action = Actions(
                        sku=sku,
                        quantity=quantity,
                        action_date=text("CURRENT_TIMESTAMP"),
                        action_type="BUY"
                    )
                    session.add(action)

                session.commit()
                print(f"Product {name} added successfully.")

    except KeyboardInterrupt:
        print("\nExiting the mode.")


def info_product():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT * FROM products"))

        print(tabulate(
            result.fetchall(),
            headers=result.keys(),
            tablefmt="grid"
        ))


def info_actions():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT * FROM actions"))

        print(tabulate(
            result.fetchall(),
            headers=result.keys(),
            tablefmt="grid"
        ))


def delete_out_of_stock():
    confirmation = input(
        "Are you sure you want to delete all products with zero stock? (yes/no): "
    )

    if confirmation.lower() != "yes":
        print("Operation cancelled.")
        return

    with Session(engine) as session:
        statement = delete(Product).where(Product.quantity == 0)
        result = session.execute(statement)
        session.commit()

        print(f"{result.rowcount} product(s) deleted.")


def update_product():
    try:
        while True:
            with Session(engine) as session:
                sku = input("Enter SKU to update product info: ").strip()
                product = session.get(Product, sku)

                if product:
                    print(f"Current SKU: {product.sku}")
                    new_sku = input(
                        "Enter new SKU (or press Enter to keep current): "
                    ).strip()

                    if new_sku and new_sku != sku:
                        existing_product = session.get(Product, new_sku)

                        if existing_product:
                            print(
                                f"Product with SKU {new_sku} already exists."
                            )
                            continue

                        session.execute(
                            update(Actions)
                            .where(Actions.sku == sku)
                            .values(sku=new_sku)
                        )

                        product.sku = new_sku

                    print(f"Current Name: {product.name}")
                    new_name = input(
                        "Enter new name (or press Enter to keep current): "
                    ).strip()

                    if new_name:
                        product.name = new_name

                    print(f"Current Brand: {product.brand}")
                    new_brand = input(
                        "Enter new brand (or press Enter to keep current): "
                    ).strip()

                    if new_brand:
                        product.brand = new_brand

                    print(f"Current Unit Price: {product.unit_price}")
                    new_unit_price = get_valid_input(
                        "Enter new unit price (or press Enter to keep current): ",
                        float,
                        minimum=0,
                        allow_empty=True
                    )

                    if new_unit_price is not None:
                        product.unit_price = new_unit_price

                    print(f"Current Quantity: {product.quantity}")
                    old_quantity = product.quantity

                    new_quantity = get_valid_input(
                        "Enter new quantity (or press Enter to keep current): ",
                        int,
                        minimum=0,
                        allow_empty=True
                    )

                    if new_quantity is not None:
                        product.quantity = new_quantity

                        if new_quantity != old_quantity:
                            action = Actions(
                                sku=product.sku,
                                quantity=abs(new_quantity - old_quantity),
                                action_date=text("CURRENT_TIMESTAMP"),
                                action_type="ADJUST"
                            )
                            session.add(action)

                    session.commit()
                    print(f"Product {sku} updated successfully.")

                else:
                    print(f"No product found with SKU {sku}.")

    except KeyboardInterrupt:
        print("\nExiting the mode.")


def sell_product():
    try:
        while True:
            with Session(engine) as session:
                sku = get_nonempty_input("Enter SKU to sell product: ")
                product = session.get(Product, sku)

                if product:
                    print(f"Current Quantity: {product.quantity}")

                    quantity_to_sell = get_valid_input(
                        "Enter quantity to sell: ",
                        int,
                        minimum=1
                    )

                    if quantity_to_sell <= product.quantity:
                        product.quantity -= quantity_to_sell

                        action = Actions(
                            sku=sku,
                            quantity=quantity_to_sell,
                            action_date=text("CURRENT_TIMESTAMP"),
                            action_type="SELL"
                        )

                        session.add(action)
                        session.commit()

                        print(
                            f"Sold {quantity_to_sell} units of {product.name}."
                        )

                    else:
                        print(
                            f"Not enough stock. Available quantity: "
                            f"{product.quantity}."
                        )

                else:
                    print(f"No product found with SKU {sku}.")

    except KeyboardInterrupt:
        print("\nExiting the mode.")


try:
    while True:
        print("\n========== INVENTORY MANAGEMENT ==========")
        print("Stock")
        print("Actions")
        print("Add")
        print("Sell")
        print("Update")
        print("Delete out-of-stock")
        print("Exit")

        menu = input("Choose an operation: ").strip().lower()

        if menu == "add":
            add_product()

        elif menu == "stock":
            info_product()

        elif menu == "actions":
            info_actions()

        elif menu == "sell":
            sell_product()

        elif menu == "update":
            update_product()

        elif menu == "delete out-of-stock":
            delete_out_of_stock()

        elif menu == "exit":
            break

        else:
            print("Invalid operation. Try again.")

except KeyboardInterrupt:
    print("\nExiting the program.")
