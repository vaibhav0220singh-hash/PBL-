class MemberManagement:
    def __init__(self, database):
        self.database = database

    def add_member(self, name, email):
        query = "INSERT INTO members (name, email) VALUES (?, ?)"
        self.database.execute_query(query, (name, email))

    def get_all_members(self):
        query = "SELECT * FROM members"
        return self.database.fetch_all(query)

    def get_member_by_id(self, id):
        query = "SELECT * FROM members WHERE id = ?"
        return self.database.fetch_all(query, (id,))

    def delete_member(self, id):
        query = "SELECT security_deposit FROM members WHERE id = ?"
        result = self.database.fetch_all(query, (id,))
        if not result:
            print("❌ Member not found.")
            return

        security_deposit = result[0][0]
        query = """SELECT SUM(f.amount)
                   FROM fines f 
                   JOIN transactions t ON f.transaction_id = t.id
                   WHERE t.member_id = ? AND f.paid = 0"""
        pending_fine = self.database.fetch_all(query, (id,))
        if pending_fine[0][0] is not None:
            security_deposit -= pending_fine[0][0]
        if security_deposit < 0:
            print("⚠️ Member has pending fine. Cannot delete member.")
            return
        query = "DELETE FROM members WHERE id = ?"
        self.database.execute_query(query, (id,))
        print(f"✅ Member deleted. Security deposit of ₹{security_deposit} returned.")

    def replenish_security_deposit(self, id, amount):
        query = "UPDATE members SET security_deposit = security_deposit + ? WHERE id = ?"
        self.database.execute_query(query, (amount, id))

    def get_security_deposit(self, id):
        query = "SELECT security_deposit FROM members WHERE id = ?"
        result = self.database.fetch_all(query, (id,))
        return result[0][0] if result else None

    def pay_fine(self, member_id):
        """Let a member manually pay all unpaid fines."""
        # Fetch all unpaid fines for this member
        query = """
            SELECT f.id, f.amount 
            FROM fines f 
            JOIN transactions t ON f.transaction_id = t.id
            WHERE t.member_id = ? AND f.paid = 0
        """
        fines = self.database.fetch_all(query, (member_id,))

        if not fines:
            print("✅ No unpaid fines for this member.")
            return

        total = sum(f[1] for f in fines)
        print(f"💰 Total unpaid fine: ₹{total:.2f}")

        confirm = input("Confirm payment? (yes/no): ")
        if confirm.lower() == "yes":
            update_query = """
                UPDATE fines 
                SET paid = 1 
                WHERE id IN (
                    SELECT f.id FROM fines f 
                    JOIN transactions t ON f.transaction_id = t.id
                    WHERE t.member_id = ? AND f.paid = 0
                )
            """
            self.database.execute_query(update_query, (member_id,))
            print("✅ Fine payment recorded successfully!")
        else:
            print("❌ Payment cancelled.")
