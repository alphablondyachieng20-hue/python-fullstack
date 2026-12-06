import psycopg2

# 1. Connect to the my_app_db database
try:
    conn = psycopg2.connect(
        host="localhost",
        database="my_app_db", # Changed to the new database!
        user="postgres",
        password="1234" # <--- PUT YOUR PASSWORD HERE
    )
    cursor = conn.cursor()
    print("✅ Connected to my_app_db!")

    # 2. Ask the user for input
    new_username = input("Enter a new username: ")
    new_email = input("Enter their email: ")

    # 3. Insert the data into the database
    # The %s are placeholders. This protects against SQL injection!
    sql_insert = "INSERT INTO users (username, email) VALUES (%s, %s);"
    
    # Execute the command, passing the variables as a tuple
    cursor.execute(sql_insert, (new_username, new_email))
    
    # 4. Save (commit) the changes
    conn.commit()
    print(f"🎉 User '{new_username}' added successfully!")

    # 5. Fetch and show all users
    print("\n--- Current Users in Database ---")
    cursor.execute("SELECT id, username, email FROM users;")
    all_users = cursor.fetchall() # Gets all rows
    
    for user in all_users:
        print(f"ID: {user[0]} | Username: {user[1]} | Email: {user[2]}")

    cursor.close()
    conn.close()

except Exception as e:
    print(f"❌ Error: {e}")