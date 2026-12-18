import psycopg2

def connect():
    return psycopg2.connect(
        host="localhost",
        database="Mobile_shop",
        user="postgres",
        password="Akash8904@",
        port="5432"
    )

if __name__ == "__main__":
    con = connect()
    print("POSTGRESQL connection established successfully!")
    con.close()
    