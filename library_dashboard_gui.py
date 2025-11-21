# ------------------- IMPORTS -------------------
import tkinter as tk
from tkinter import ttk, messagebox

from database import Database
from book_management import BookManagement
from member_management import MemberManagement
from transaction_management import TransactionManagement

# ------------------- DATABASE CONNECTION -------------------
db = Database("library.db")
book_mgmt = BookManagement(db)
member_mgmt = MemberManagement(db)
transaction_mgmt = TransactionManagement(db)

# ------------------- MAIN WINDOW -------------------
root = tk.Tk()
root.title("📚 Library Management System")
root.geometry("1150x720")
root.configure(bg="#1e272e")  # Dark slate background

# ------------------- STYLING -------------------
style = ttk.Style()
style.theme_use("clam")
style.configure("TButton", font=("Segoe UI", 11, "bold"), padding=6)
style.configure("TLabel", font=("Segoe UI", 11))
style.configure("Treeview.Heading", font=("Segoe UI", 11, "bold"))

# ------------------- LEFT MENU FRAME -------------------
menu_frame = tk.Frame(root, bg="#0f2027", width=240)
menu_frame.pack(side="left", fill="y")

title_label = tk.Label(
    menu_frame,
    text="📘 LIBRARY MENU",
    bg="#0f2027",
    fg="white",
    font=("Segoe UI", 16, "bold"),
    pady=20
)
title_label.pack()

def make_button(text, command):
    btn = tk.Button(
        menu_frame,
        text=text,
        font=("Segoe UI", 11, "bold"),
        bg="#203a43",
        fg="white",
        relief="flat",
        activebackground="#2c5364",
        activeforeground="white",
        command=command
    )
    btn.pack(fill="x", padx=15, pady=5)

    # Hover color animation
    def on_enter(e): btn.config(bg="#16a085")
    def on_leave(e): btn.config(bg="#203a43")
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)

# ------------------- MAIN SCROLLABLE AREA -------------------
main_frame = tk.Frame(root, bg="#1e272e")
main_frame.pack(side="left", fill="both", expand=True)

canvas = tk.Canvas(main_frame, bg="#1e272e", highlightthickness=0)
scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
scrollable_frame = tk.Frame(canvas, bg="#1e272e")

scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)
canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# ------------------- CONTENT AREA -------------------
content_label = tk.Label(
    scrollable_frame,
    text="🏫 Welcome to the Library Management System",
    font=("Segoe UI", 20, "bold"),
    bg="#1e272e",
    fg="#00cec9",
    pady=20
)
content_label.pack()

content_container = tk.Frame(scrollable_frame, bg="#2f3640", bd=3, relief="ridge")
content_container.pack(fill="both", expand=True, padx=25, pady=15)

def clear_content():
    for widget in content_container.winfo_children():
        widget.destroy()

# ------------------- HELPER FUNCTION -------------------
def display_table(columns, data, parent=content_container):
    tree = ttk.Treeview(parent, columns=columns, show="headings", height=15)
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, anchor="center", width=150)
    tree.pack(fill="both", expand=True, padx=10, pady=10)
    for row in data:
        tree.insert("", "end", values=row)

# ------------------- MENU LOGIC -------------------
def add_book_ui():
    clear_content()
    tk.Label(content_container, text="➕ Add Book", font=("Segoe UI", 16, "bold"), bg="#2f3640", fg="white").pack(pady=10)
    title = tk.Entry(content_container, width=40)
    author = tk.Entry(content_container, width=40)
    tk.Label(content_container, text="Book Title:", bg="#2f3640", fg="white").pack()
    title.pack()
    tk.Label(content_container, text="Author:", bg="#2f3640", fg="white").pack()
    author.pack()
    tk.Button(content_container, text="Add Book", bg="#16a085", fg="white",
              command=lambda: [book_mgmt.add_book(title.get(), author.get()), messagebox.showinfo("✅ Success", "Book Added!")]).pack(pady=10)

def add_member_ui():
    clear_content()
    tk.Label(content_container, text="👤 Add Member", font=("Segoe UI", 16, "bold"), bg="#2f3640", fg="white").pack(pady=10)
    name = tk.Entry(content_container, width=40)
    email = tk.Entry(content_container, width=40)
    tk.Label(content_container, text="Name:", bg="#2f3640", fg="white").pack()
    name.pack()
    tk.Label(content_container, text="Email:", bg="#2f3640", fg="white").pack()
    email.pack()
    tk.Button(content_container, text="Add Member", bg="#3498db", fg="white",
              command=lambda: [member_mgmt.add_member(name.get(), email.get()), messagebox.showinfo("✅ Success", "Member Added!")]).pack(pady=10)

def issue_book_ui():
    clear_content()
    tk.Label(content_container, text="📖 Issue Book", font=("Segoe UI", 16, "bold"), bg="#2f3640", fg="white").pack(pady=10)
    book_id = tk.Entry(content_container, width=40)
    member_id = tk.Entry(content_container, width=40)
    tk.Label(content_container, text="Book ID:", bg="#2f3640", fg="white").pack()
    book_id.pack()
    tk.Label(content_container, text="Member ID:", bg="#2f3640", fg="white").pack()
    member_id.pack()
    tk.Button(content_container, text="Issue", bg="#27ae60", fg="white",
              command=lambda: [transaction_mgmt.issue_book(int(book_id.get()), int(member_id.get())), messagebox.showinfo("✅ Success", "Book Issued!")]).pack(pady=10)

def return_book_ui():
    clear_content()
    tk.Label(content_container, text="📦 Return Book", font=("Segoe UI", 16, "bold"), bg="#2f3640", fg="white").pack(pady=10)
    book_id = tk.Entry(content_container, width=40)
    damaged = tk.Entry(content_container, width=40)
    tk.Label(content_container, text="Book ID:", bg="#2f3640", fg="white").pack()
    book_id.pack()
    tk.Label(content_container, text="Is book damaged? (yes/no):", bg="#2f3640", fg="white").pack()
    damaged.pack()
    tk.Button(content_container, text="Return", bg="#c0392b", fg="white",
              command=lambda: [transaction_mgmt.return_book(int(book_id.get()), damaged.get().lower() == "yes"), messagebox.showinfo("✅ Returned", "Book Returned!")]).pack(pady=10)

def show_all_books():
    clear_content()
    tk.Label(content_container, text="📚 All Books", font=("Segoe UI", 16, "bold"), bg="#2f3640", fg="white").pack(pady=10)
    display_table(("ID", "Title", "Author", "Status"), book_mgmt.get_all_books())

def show_all_members():
    clear_content()
    tk.Label(content_container, text="👥 All Members", font=("Segoe UI", 16, "bold"), bg="#2f3640", fg="white").pack(pady=10)
    display_table(("ID", "Name", "Email", "Deposit"), member_mgmt.get_all_members())

def show_all_transactions():
    clear_content()
    tk.Label(content_container, text="📊 All Transactions", font=("Segoe UI", 16, "bold"), bg="#2f3640", fg="white").pack(pady=10)
    display_table(("ID", "Book ID", "Member ID", "Issue Date", "Return Date", "Fine"), transaction_mgmt.get_all_transactions())

def show_issued_books():
    clear_content()
    tk.Label(content_container, text="📦 Issued Books", font=("Segoe UI", 16, "bold"), bg="#2f3640", fg="white").pack(pady=10)
    display_table(("ID", "Title", "Author", "Status"), book_mgmt.get_issued_books())

def show_fined_members():
    clear_content()
    tk.Label(content_container, text="💰 Defaulters (Unpaid Fines)", font=("Segoe UI", 16, "bold"), bg="#2f3640", fg="white").pack(pady=10)
    display_table(("Member ID", "Name", "Fine"), transaction_mgmt.get_members_to_be_fined())

def delete_book_ui():
    clear_content()
    tk.Label(content_container, text="🗑️ Delete Book", font=("Segoe UI", 16, "bold"), bg="#2f3640", fg="white").pack(pady=10)
    book_id = tk.Entry(content_container, width=40)
    tk.Label(content_container, text="Book ID:", bg="#2f3640", fg="white").pack()
    book_id.pack()
    tk.Button(content_container, text="Delete", bg="#e74c3c", fg="white",
              command=lambda: [book_mgmt.delete_book(int(book_id.get())), messagebox.showinfo("✅ Deleted", "Book Deleted!")]).pack(pady=10)

def delete_member_ui():
    clear_content()
    tk.Label(content_container, text="🗑️ Delete Member", font=("Segoe UI", 16, "bold"), bg="#2f3640", fg="white").pack(pady=10)
    member_id = tk.Entry(content_container, width=40)
    tk.Label(content_container, text="Member ID:", bg="#2f3640", fg="white").pack()
    member_id.pack()
    tk.Button(content_container, text="Delete", bg="#e74c3c", fg="white",
              command=lambda: [member_mgmt.delete_member(int(member_id.get())), messagebox.showinfo("✅ Deleted", "Member Deleted!")]).pack(pady=10)

def replenish_deposit_ui():
    clear_content()
    tk.Label(content_container, text="💵 Replenish Deposit", font=("Segoe UI", 16, "bold"), bg="#2f3640", fg="white").pack(pady=10)
    member_id = tk.Entry(content_container, width=40)
    amount = tk.Entry(content_container, width=40)
    tk.Label(content_container, text="Member ID:", bg="#2f3640", fg="white").pack()
    member_id.pack()
    tk.Label(content_container, text="Amount:", bg="#2f3640", fg="white").pack()
    amount.pack()
    tk.Button(content_container, text="Replenish", bg="#27ae60", fg="white",
              command=lambda: [member_mgmt.replenish_security_deposit(int(member_id.get()), float(amount.get())), messagebox.showinfo("✅ Done", "Deposit Updated!")]).pack(pady=10)

def search_books_ui():
    clear_content()
    tk.Label(content_container, text="🔍 Search Books", font=("Segoe UI", 16, "bold"), bg="#2f3640", fg="white").pack(pady=10)
    keyword = tk.Entry(content_container, width=50)
    keyword.pack()
    tk.Button(content_container, text="Search", bg="#f39c12", fg="white",
              command=lambda: display_table(("ID", "Title", "Author", "Status"), book_mgmt.search_books(keyword.get()))).pack(pady=10)

# -------- PAY FINE OPTION (Option 14) ----------
def pay_fine_ui():
    clear_content()
    tk.Label(content_container, text="💰 Pay Member Fine", font=("Segoe UI", 16, "bold"), bg="#2f3640", fg="white").pack(pady=10)
    tk.Label(content_container, text="Enter Member ID:", bg="#2f3640", fg="white").pack()
    mid_entry = tk.Entry(content_container, width=30)
    mid_entry.pack(pady=5)

    results_frame = tk.Frame(content_container, bg="#2f3640")
    results_frame.pack(fill="both", expand=True, pady=10)
    total_label = tk.Label(results_frame, text="", bg="#2f3640", fg="white", font=("Segoe UI", 12, "bold"))
    total_label.pack(pady=8)

    def load_fines():
        for w in results_frame.pack_slaves():
            if isinstance(w, ttk.Treeview):
                w.destroy()
        try:
            mid = int(mid_entry.get())
        except:
            messagebox.showerror("Error", "Enter a valid Member ID")
            return

        q = """
            SELECT f.id, t.id, b.title, f.amount
            FROM fines f
            JOIN transactions t ON f.transaction_id = t.id
            JOIN books b ON t.book_id = b.id
            WHERE t.member_id = ? AND f.paid = 0
        """
        rows = db.fetch_all(q, (mid,))
        if not rows:
            total_label.config(text=f"No unpaid fines for Member ID {mid}")
            return

        tree = ttk.Treeview(results_frame, columns=("Fine ID", "Txn ID", "Book Title", "Amount"), show="headings")
        for col in ("Fine ID", "Txn ID", "Book Title", "Amount"):
            tree.heading(col, text=col)
            tree.column(col, anchor="center", width=180)
        tree.pack(fill="both", expand=True, padx=10, pady=5)

        total = 0.0
        fine_ids = []
        for r in rows:
            tree.insert("", "end", values=r)
            fine_ids.append(str(r[0]))
            total += float(r[3])
        total_label.config(text=f"Total Fine: ₹{total:.2f}")

        def confirm_payment():
            if not messagebox.askyesno("Confirm", f"Mark ₹{total:.2f} as paid for Member {mid}?"):
                return
            ids = ",".join(fine_ids)
            db.execute_query(f"UPDATE fines SET paid = 1 WHERE id IN ({ids})")
            messagebox.showinfo("✅ Success", "Fine Paid Successfully!")
            load_fines()

        tk.Button(results_frame, text="Confirm Payment", bg="#16a085", fg="white", command=confirm_payment).pack(pady=8)

    tk.Button(content_container, text="Load Unpaid Fines", bg="#f39c12", fg="white", command=load_fines).pack(pady=5)

def exit_app():
    if messagebox.askyesno("Exit", "Exit the Library System?"):
        root.destroy()

# ------------------- MENU BUTTONS -------------------
make_button("1.  Add Book", add_book_ui)
make_button("2.  Add Member", add_member_ui)
make_button("3.  Issue Book", issue_book_ui)
make_button("4.  Return Book", return_book_ui)
make_button("5.  Books", show_all_books)
make_button("6.  Members", show_all_members)
make_button("7.  Transactions", show_all_transactions)
make_button("8.  Issued Books", show_issued_books)
make_button("9.  Defaulters", show_fined_members)
make_button("10. Delete Book", delete_book_ui)
make_button("11. Delete Member", delete_member_ui)
make_button("12. Replenish Deposit", replenish_deposit_ui)
make_button("13. Search Books", search_books_ui)
make_button("14. Pay Fine", pay_fine_ui)
make_button("15. Exit", exit_app)

# ------------------- MAIN LOOP -------------------
root.mainloop()
