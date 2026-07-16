def register_user(username, email, password):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """
        INSERT INTO users (username, email, password)
        VALUES (%s, %s, %s)
        """

        cursor.execute(query, (username, email, password))
        conn.commit()

        print("✅ User inserted successfully!")
        print("Rows inserted:", cursor.rowcount)

        cursor.close()
        conn.close()

    except Exception as e:
        print("❌ Database Error:")
        print(e)