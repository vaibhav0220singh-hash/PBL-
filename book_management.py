class BookManagement:
    def __init__(self, database):
        self.database = database

    def add_book(self, title, author):
        query = "INSERT INTO books (title, author) VALUES (?, ?)"
        self.database.execute_query(query, (title, author))

    def get_all_books(self):
        query = "SELECT * FROM books"
        return self.database.fetch_all(query)

    def get_book_by_id(self, id):
        query = "SELECT * FROM books WHERE id = ?"
        return self.database.fetch_all(query, (id,))

    def update_book_status(self, id, status):
        query = "UPDATE books SET status = ? WHERE id = ?"
        self.database.execute_query(query, (status, id))

    def delete_book(self, id):
        query = "DELETE FROM books WHERE id = ?"
        self.database.execute_query(query, (id,))

    def get_issued_books(self):
        query = "SELECT * FROM books WHERE status = 'Issued'"
        return self.database.fetch_all(query)

    def search_books(self, keyword):
        """Search books by part of title or author name."""
        query = """
            SELECT * FROM books
            WHERE title LIKE ? OR author LIKE ?
        """
        results = self.database.fetch_all(query, ('%' + keyword + '%', '%' + keyword + '%'))
        return results
