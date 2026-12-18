from database import connect


# 1. Add Mobile
def add_mobile():
    brand = input("Enter brand: ").strip()
    model = input("Enter model: ").strip()
    price = int(input("Enter price: "))
    quantity = int(input("Enter quantity: "))

    con = connect()
    cur = con.cursor()

    cur.execute(
        "SELECT brand_id FROM brands WHERE brand_name ILIKE %s",
        (brand,)
    )
    result = cur.fetchone()

    if result:
        cur.execute("""
            INSERT INTO mobiles (brand_id, model, price, quantity)
            VALUES (%s, %s, %s, %s)
        """, (result[0], model, price, quantity))

        con.commit()
        print("Mobile added successfully!")
    else:
        print("Brand not found! Please use an existing brand.")

    cur.close()
    con.close()


# 2. View Mobiles
def view_mobiles():
    con = connect()
    cur = con.cursor()

    cur.execute("""
        SELECT m.mobile_id, b.brand_name, m.model,
               m.price, m.quantity
        FROM mobiles m
        INNER JOIN brands b
        ON m.brand_id = b.brand_id
        ORDER BY m.mobile_id
    """)

    rows = cur.fetchall()

    print("\n--- MOBILE INVENTORY ---")

    if rows:
        for row in rows:
            print(row)
    else:
        print("No mobile records found!")

    cur.close()
    con.close()


# 3. Search Mobile
def search_mobile():
    brand = input("Enter brand name: ").strip()

    con = connect()
    cur = con.cursor()

    cur.execute("""
        SELECT m.mobile_id, b.brand_name, m.model,
               m.price, m.quantity
        FROM mobiles m
        INNER JOIN brands b
        ON m.brand_id = b.brand_id
        WHERE b.brand_name ILIKE %s
    """, (brand,))

    rows = cur.fetchall()

    if rows:
        for row in rows:
            print(row)
    else:
        print("No matching mobiles found!")

    cur.close()
    con.close()


# 4. Update Stock
def update_stock():
    mobile_id = int(input("Enter mobile ID: "))
    quantity = int(input("Enter new quantity: "))

    con = connect()
    cur = con.cursor()

    cur.execute("""
        UPDATE mobiles
        SET quantity = %s
        WHERE mobile_id = %s
    """, (quantity, mobile_id))

    con.commit()

    if cur.rowcount > 0:
        print("Stock updated successfully!")
    else:
        print("Mobile ID not found!")

    cur.close()
    con.close()


# 5. Delete Mobile
def delete_mobile():
    mobile_id = int(input("Enter mobile ID: "))

    con = connect()
    cur = con.cursor()

    cur.execute(
        "DELETE FROM mobiles WHERE mobile_id = %s",
        (mobile_id,)
    )

    con.commit()

    if cur.rowcount > 0:
        print("Mobile deleted successfully!")
    else:
        print("Mobile ID not found!")

    cur.close()
    con.close()


# 6. Low Stock Report
def low_stock():
    con = connect()
    cur = con.cursor()

    cur.execute("""
        SELECT model, quantity
        FROM mobiles
        WHERE quantity < 6
    """)

    rows = cur.fetchall()

    print("\n--- LOW STOCK REPORT ---")

    if rows:
        for row in rows:
            print(row)
    else:
        print("No low-stock mobiles!")

    cur.close()
    con.close()


# Main Menu
def main():
    while True:
        print("\n===== MOBILE SHOP INVENTORY =====")
        print("1. Add Mobile")
        print("2. View Mobiles")
        print("3. Search Mobile")
        print("4. Update Stock")
        print("5. Delete Mobile")
        print("6. Low Stock Report")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                add_mobile()

            elif choice == "2":
                view_mobiles()

            elif choice == "3":
                search_mobile()

            elif choice == "4":
                update_stock()

            elif choice == "5":
                delete_mobile()

            elif choice == "6":
                low_stock()

            elif choice == "7":
                print("Thank you!")
                break

            else:
                print("Invalid choice! Try again.")

        except Exception as error:
            print("Error:", error)


if __name__ == "__main__":
    main()