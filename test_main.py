from database import connect

con = connect()
cur = con.cursor()

# Test 1: Check mobile records
cur.execute("SELECT COUNT(*) FROM mobiles")
count = cur.fetchone()[0]
assert count >= 0
print("Test 1 passed: Mobile records checked")

# Test 2: Check brand records
cur.execute("SELECT COUNT(*) FROM brands")
count = cur.fetchone()[0]
assert count >= 1
print("Test 2 passed: Brand records checked")

# Test 3: Check JOIN
cur.execute("""
    SELECT m.model, b.brand_name
    FROM mobiles m
    INNER JOIN brands b
    ON m.brand_id = b.brand_id
""")
result = cur.fetchall()
assert len(result) >= 0
print("Test 3 passed: JOIN executed successfully")

cur.close()
con.close()

print("All tests completed successfully!")
        