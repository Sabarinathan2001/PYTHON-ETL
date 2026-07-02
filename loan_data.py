from db_connection import get_connection

def load(df):

    conn = get_connection()

    cursor = conn.cursor()

    for index, row in df.iterrows():

        cursor.execute("""
        INSERT INTO t_Users
        (
            Id,
            Name,
            UserName,
            Email,
            Phone,
            Website
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """,

        row["id"],
        row["name"],
        row["username"],
        row["email"],
        row["phone"],
        row["website"]
        )

    conn.commit()

    cursor.close()

    conn.close()