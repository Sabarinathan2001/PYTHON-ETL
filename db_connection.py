import pyodbc
from config import SERVER, DATABASE, DRIVER, USERNAME, PASSWORD

def get_connection():
    conn = pyodbc.connect(
        f"""
        DRIVER={{{DRIVER}}};
        SERVER={SERVER};
        DATABASE={DATABASE};
        UID={USERNAME};
        PWD={PASSWORD};
        TrustServerCertificate=yes;
        """
    )

    return conn