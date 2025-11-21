import tkinter as tk
from tkinter import ttk, messagebox
from database import Database
from book_management import BookManagement
from member_management import MemberManagement
from transaction_management import TransactionManagement

# Initialize system
db = Database("library.db")
book_mgmt = BookManagement(db)
member_mgmt = MemberManagement(db)
transaction_mgmt = TransactionManagement(db)

root = tk.Tk()
root.title("📚 Library Management System")
root.geometry("950x700")
root.config(bg="#f4f4f4")

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=10, pady=10)

# Helper function for table display
def display_table(frame, columns, data):
    for widget in frame.winfo_children():
        widget.destroy()
    tree = ttk.Treeview(frame, columns=columns, show="headings")
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, anchor=tk.CENTER, width=150)
    tree.pack(fill="both", expand=True)
    for row in data:
        tree.insert("", tk.END, values=row)
    return tree

# ============= TAB 1: ADD BOOK =================
tab1 = tk.Frame(notebook, bg="white")
notebook.add(tab1, text="1. Add Book")

tk.Label(tab1, text="Book Title:", bg="white", font=("Arial", 12)).pack(pady=10)
entry_title = tk.Entry(tab1, width=50)
entry_title.pack()
tk.Label(tab1, text="Author:", bg="white", font=("Arial", 12)).pack(pady=10)
entry_author = tk.Entry(tab1, width=50)
entry_author.pack()

def add_book():
    title, author = entry_title.get(), entry_author.get()
    if not title or not author:
        messagebox.showwarning("Input Error", "Enter both title and author.")
        return
    book_mgmt.add_book(title, author)
    messagebox.showinfo("Success", f"Book '{title}' added.")
    entry_title.delete(0, tk.END)
    entry_author.delete(0, tk.END)

tk.Button(tab1, text="Add Book", command=add_book, bg="#4CAF50", fg="white", font=("Arial", 12)).pack(pady=20)

# ============= TAB 2: ADD MEMBER =================
tab2 = tk.Frame(notebook, bg="white")
notebook.add(tab2, text="2. Add Member")

tk.Label(tab2, text="Member Name:", bg="white", font=("Arial", 12)).pack(pady=10)
entry_name = tk.Entry(tab2, width=50)
entry_name.pack()
tk.Label(tab2, text="Email:", bg="white", font=("Arial", 12)).pack(pady=10)
entry_email = tk.Entry(tab2, width=50)
entry_email.pack()

def add_member():
    name, email = entry_name.get(), entry_email.get()
    if not name or not email:
        messagebox.showwarning("Input Error", "Enter both name and email.")
        return
    member_mgmt.add_member(name, email)
    messagebox.showinfo("Success", f"Member '{name}' added.")
    entry_name.delete(0, tk.END)
    entry_email.delete(0, tk.END)

tk.Button(tab2, text="Add Member", command=add_member, bg="#2196F3", fg="white", font=("Arial", 12)).pack(pady=20)

# ============= TAB 3: ISSUE BOOK =================
tab3 = tk.Frame(notebook, bg="white")
notebook.add(tab3, text="3. Issue Book")

tk.Label(tab3, text="Book ID:", bg="white").pack(pady=5)
entry_issue_book = tk.Entry(tab3)
entry_issue_book.pack()
tk.Label(tab3, text="Member ID:", bg="white").pack(pady=5)
entry_issue_member = tk.Entry(tab3)
entry_issue_member.pack()

def issue_book():
    try:
        book_id = int(entry_issue_book.get())
        member_id = int(entry_issue_member.get())
        transaction_mgmt.issue_book(book_id, member_id)
        messagebox.showinfo("Issued", "Book issued successfully.")
    except ValueError:
        messagebox.showerror("Error", "Enter valid numeric IDs.")

tk.Button(tab3, text="Issue Book", command=issue_book, bg="#673AB7", fg="white").pack(pady=15)

# ============= TAB 4: RETURN BOOK =================
tab4 = tk.Frame(notebook, bg="white")
notebook.add(tab4, text="4. Return Book")

tk.Label(tab4, text="Book ID:", bg="white").pack(pady=5)
entry_return_book = tk.Entry(tab4)
entry_return_book.pack()
tk.Label(tab4, text="Is Book Damaged? (yes/no):", bg="white").pack(pady=5)
entry_damaged = tk.Entry(tab4)
entry_damaged.pack()

def return_book():
    try:
        book_id = int(entry_return_book.get())
        damaged = entry_damaged.get().lower() == "yes"
        transaction_mgmt.return_book(book_id, damaged)
        messagebox.showinfo("Returned", "Book returned successfully.")
    except ValueError:
        messagebox.showerror("Error", "Invalid input.")

tk.Button(tab4, text="Return Book", command=return_book, bg="#009688", fg="white").pack(pady=15)

# ============= TAB 5: GET ALL BOOKS =================
tab5 = tk.Frame(notebook)
notebook.add(tab5, text="5. All Books")

def show_books():
    data = book_mgmt.get_all_books()
    display_table(tab5, ("ID", "Title", "Author", "Status"), data)

tk.Button(tab5, text="Refresh Books", command=show_books, bg="#4CAF50", fg="white").pack(pady=10)

# ============= TAB 6: GET ALL MEMBERS =================
tab6 = tk.Frame(notebook)
notebook.add(tab6, text="6. All Members")

def show_members():
    data = member_mgmt.get_all_members()
    display_table(tab6, ("ID", "Name", "Email", "Deposit"), data)

tk.Button(tab6, text="Refresh Members", command=show_members, bg="#2196F3", fg="white").pack(pady=10)

# ============= TAB 7: TRANSACTIONS =================
tab7 = tk.Frame(notebook)
notebook.add(tab7, text="7. Transactions")

def show_transactions():
    data = transaction_mgmt.get_all_transactions()
    display_table(tab7, ("ID", "Book ID", "Member ID", "Issue Date", "Return Date", "Fine"), data)

tk.Button(tab7, text="Refresh Transactions", command=show_transactions, bg="#9C27B0", fg="white").pack(pady=10)

# ============= TAB 8: ISSUED BOOKS =================
tab8 = tk.Frame(notebook)
notebook.add(tab8, text="8. Issued Books")

def show_issued():
    data = book_mgmt.get_issued_books()
    display_table(tab8, ("ID", "Title", "Author", "Status"), data)

tk.Button(tab8, text="Refresh Issued", command=show_issued, bg="#FFC107", fg="black").pack(pady=10)

# ============= TAB 9: MEMBERS TO BE FINED =================
tab9 = tk.Frame(notebook)
notebook.add(tab9, text="9. Members to be Fined")

def show_fines():
    data = transaction_mgmt.get_members_to_be_fined()
    display_table(tab9, ("Member ID", "Name", "Fine"), data)

tk.Button(tab9, text="Show Fines", command=show_fines, bg="#E91E63", fg="white").pack(pady=10)

# ============= TAB 10: DELETE BOOK =================
tab10 = tk.Frame(notebook, bg="white")
notebook.add(tab10, text="10. Delete Book")

tk.Label(tab10, text="Book ID:", bg="white").pack(pady=10)
entry_delete_book = tk.Entry(tab10)
entry_delete_book.pack()

def delete_book():
    try:
        bid = int(entry_delete_book.get())
        book_mgmt.delete_book(bid)
        messagebox.showinfo("Deleted", "Book deleted.")
    except ValueError:
        messagebox.showerror("Error", "Enter valid Book ID.")

tk.Button(tab10, text="Delete", command=delete_book, bg="#f44336", fg="white").pack(pady=15)

# ============= TAB 11: DELETE MEMBER =================
tab11 = tk.Frame(notebook, bg="white")
notebook.add(tab11, text="11. Delete Member")

tk.Label(tab11, text="Member ID:", bg="white").pack(pady=10)
entry_delete_member = tk.Entry(tab11)
entry_delete_member.pack()

def delete_member():
    try:
        mid = int(entry_delete_member.get())
        member_mgmt.delete_member(mid)
    except ValueError:
        messagebox.showerror("Error", "Enter valid Member ID.")

tk.Button(tab11, text="Delete Member", command=delete_member, bg="#f44336", fg="white").pack(pady=15)

# ============= TAB 12: REPLENISH SECURITY DEPOSIT =================
tab12 = tk.Frame(notebook, bg="white")
notebook.add(tab12, text="12. Replenish Deposit")

tk.Label(tab12, text="Member ID:", bg="white").pack(pady=10)
entry_dep_id = tk.Entry(tab12)
entry_dep_id.pack()
tk.Label(tab12, text="Amount:", bg="white").pack(pady=10)
entry_dep_amount = tk.Entry(tab12)
entry_dep_amount.pack()

def replenish():
    try:
        mid = int(entry_dep_id.get())
        amt = float(entry_dep_amount.get())
        member_mgmt.replenish_security_deposit(mid, amt)
        messagebox.showinfo("Updated", "Deposit replenished.")
    except ValueError:
        messagebox.showerror("Error", "Invalid input.")

tk.Button(tab12, text="Replenish", command=replenish, bg="#795548", fg="white").pack(pady=15)

# ============= TAB 13: SEARCH BOOKS =================
tab13 = tk.Frame(notebook)
notebook.add(tab13, text="13. Search Books")

tk.Label(tab13, text="Keyword:", bg="white").pack(pady=10)
entry_search = tk.Entry(tab13, width=40)
entry_search.pack()

def search_books():
    key = entry_search.get()
    data = book_mgmt.search_books(key)
    display_table(tab13, ("ID", "Title", "Author", "Status"), data)

tk.Button(tab13, text="Search", command=search_books, bg="#03A9F4", fg="white").pack(pady=15)

# ============= TAB 14: PAY FINE =================
tab14 = tk.Frame(notebook)
notebook.add(tab14, text="14. Pay Fine")

tk.Label(tab14, text="Member ID:", bg="white").pack(pady=10)
entry_fine_id = tk.Entry(tab14)
entry_fine_id.pack()

def pay_fine():
    try:
        mid = int(entry_fine_id.get())
        member_mgmt.pay_fine(mid)
    except ValueError:
        messagebox.showerror("Error", "Enter valid Member ID.")

tk.Button(tab14, text="Pay Fine", command=pay_fine, bg="#FF5722", fg="white").pack(pady=15)

# ============= TAB 15: EXIT =================
tab15 = tk.Frame(notebook, bg="white")
notebook.add(tab15, text="15. Exit")

tk.Label(tab15, text="Click below to close the system.", bg="white", font=("Arial", 14)).pack(pady=20)
tk.Button(tab15, text="Exit", command=root.destroy, bg="#000", fg="white", font=("Arial", 12)).pack(pady=30)

root.mainloop()
