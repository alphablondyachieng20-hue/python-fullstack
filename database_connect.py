import psycopg2

# 1. Connect to the database
# Note: I am connecting to the default 'postgres' database here just to test
try:
    connection = psycopg2.connect(
        host="localhost",
        database="postgres", 
        user="postgres",
        password="1234" # <--- CHANGE THIS to your actual password
    )
    cursor = connection.cursor()
    print("✅ Successfully connected to PostgreSQL!")

    # 2. Run a SQL query
    cursor.execute("SELECT version();")
    db_version = cursor.fetchone()
    print(f"Database version: {db_version}")

    # 3. Close the connection
    cursor.close()
    connection.close()

except Exception as error:
    print(f"❌ Error connecting to database: {error}")