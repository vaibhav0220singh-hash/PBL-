
import sqlite3

class Database:
    def __init__(self, db_name):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_tables()
        self.ensure_fines_column()  
    def create_tables(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                status TEXT DEFAULT 'Available'
            )
        ''')

        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS members (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                security_deposit REAL DEFAULT 2000
            )
        ''')

        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY,
                book_id INTEGER NOT NULL,
                member_id INTEGER NOT NULL,
                issue_date TEXT NOT NULL,
                return_date TEXT,
                fine REAL DEFAULT 0,
                FOREIGN KEY (book_id) REFERENCES books (id),
                FOREIGN KEY (member_id) REFERENCES members (id)
            )
        ''')

        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS fines (
                id INTEGER PRIMARY KEY,
                transaction_id INTEGER NOT NULL,
                amount REAL NOT NULL,
                paid INTEGER DEFAULT 0,
                FOREIGN KEY (transaction_id) REFERENCES transactions (id)
            )
        ''')

        self.conn.commit()
    def ensure_fines_column(self):
        """Check if 'fines' column exists in members table, and add it if missing."""
        self.cursor.execute("PRAGMA table_info(members)")
        columns = [col[1] for col in self.cursor.fetchall()]

        if "fines" not in columns:
            print("🛠 Adding 'fines' column to members table...")
            self.cursor.execute("ALTER TABLE members ADD COLUMN fines REAL DEFAULT 0")
            self.conn.commit()
            print("✅ 'fines' column added successfully!")

    def execute_query(self, query, params=()):
        self.cursor.execute(query, params)
        self.conn.commit()

    def fetch_all(self, query, params=()):
        self.cursor.execute(query, params)
        return self.cursor.fetchall()

    def close_connection(self):
        self.conn.close()


    def connect_db():
      import sqlite3
      return sqlite3.connect("library.db")


