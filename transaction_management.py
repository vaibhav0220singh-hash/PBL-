import datetime

class TransactionManagement:
    def __init__(self, database):
        self.database = database

    def issue_book(self, book_id, member_id):
        query = "SELECT * FROM transactions WHERE member_id = ? AND return_date IS NULL"
        if self.database.fetch_all(query, (member_id,)):
            print("Member already has an issued book.")
            return
        query = "SELECT security_deposit FROM members WHERE id = ?"
        security_deposit = self.database.fetch_all(query, (member_id,))[0][0]
        if security_deposit < 2000:
            print("Member's security deposit is less than 2000. Please replenish the deposit.")
            return
        query = "INSERT INTO transactions (book_id, member_id, issue_date) VALUES (?, ?, ?)"
        self.database.execute_query(query, (book_id, member_id, datetime.date.today().isoformat()))
        self.database.execute_query("UPDATE books SET status = 'Issued' WHERE id = ?", (book_id,))

    def return_book(self, book_id, damage=False):
        query = "UPDATE transactions SET return_date = ? WHERE book_id = ? AND return_date IS NULL"
        self.database.execute_query(query, (datetime.date.today().isoformat(), book_id))
        query = "SELECT id, issue_date, member_id FROM transactions WHERE book_id = ? AND return_date = ?"
        transaction = self.database.fetch_all(query, (book_id, datetime.date.today().isoformat()))
        if transaction:
            transaction_id = transaction[0][0]
            issue_date = datetime.datetime.strptime(transaction[0][1], '%Y-%m-%d')
            return_date = datetime.datetime.strptime(datetime.date.today().isoformat(), '%Y-%m-%d')
            fine = (return_date - issue_date).days - 14
            if fine > 0:
                self.add_fine(transaction_id, fine * 0.5)
            if damage:
                self.add_fine(transaction_id, 10)
            query = "UPDATE members SET security_deposit = security_deposit - (SELECT SUM(amount) FROM fines WHERE transaction_id = ? AND paid = 0) WHERE id = ?"
            self.database.execute_query(query, (transaction_id, transaction[0][2]))
        self.database.execute_query("UPDATE books SET status = 'Available' WHERE id = ?", (book_id,))

    def add_fine(self, transaction_id, amount):
        query = "INSERT INTO fines (transaction_id, amount) VALUES (?, ?)"
        self.database.execute_query(query, (transaction_id, amount))

    def get_all_transactions(self, start_date=None, end_date=None):
        if start_date is None and end_date is None:
            query = "SELECT * FROM transactions"
            return self.database.fetch_all(query)
        else:
            query = "SELECT * FROM transactions WHERE issue_date BETWEEN ? AND ?"
            return self.database.fetch_all(query, (start_date, end_date))

    def get_members_to_be_fined(self):
        query = """
            SELECT m.id, m.name, SUM(f.amount) as total_fine
            FROM members m
            JOIN transactions t ON m.id = t.member_id
            JOIN fines f ON t.id = f.transaction_id
            WHERE f.paid = 0
            GROUP BY m.id, m.name
        """
        return self.database.fetch_all(query)