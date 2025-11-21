from database import Database
from book_management import BookManagement
from member_management import MemberManagement
from transaction_management import TransactionManagement

def main():
    database = Database('library.db')
    book_management = BookManagement(database)
    member_management = MemberManagement(database)
    transaction_management = TransactionManagement(database)

    while True:
        print("\n================== LIBRARY MANAGEMENT SYSTEM ==================")
        print("1.  Add book")
        print("2.  Add member")
        print("3.  Issue book")
        print("4.  Return book")
        print("5.  Get all books")
        print("6.  Get all members")
        print("7.  Get all transactions")
        print("8.  Get issued books")
        print("9.  Get members to be fined")
        print("10. Delete book")
        print("11. Delete member")
        print("12. Replenish security deposit")
        print("13. Search books by title/author")
        print("14. Pay member fine")
        print("15. Exit")
        print("===============================================================")

        choice = input("Enter your choice: ")

        if choice == '1':
            title = input("Enter book title: ")
            author = input("Enter book author: ")
            book_management.add_book(title, author)

        elif choice == '2':
            name = input("Enter member name: ")
            email = input("Enter member email: ")
            member_management.add_member(name, email)

        elif choice == '3':
            book_id = int(input("Enter book id: "))
            member_id = int(input("Enter member id: "))
            transaction_management.issue_book(book_id, member_id)

        elif choice == '4':
            book_id = int(input("Enter book id: "))
            damage = input("Is the book damaged? (yes/no): ")
            transaction_management.return_book(book_id, damage.lower() == 'yes')

        elif choice == '5':
            books = book_management.get_all_books()
            for book in books:
                print(book)

        elif choice == '6':
            members = member_management.get_all_members()
            for member in members:
                print(member)

        elif choice == '7':
            print("1. All time")
            print("2. Between given dates")
            transaction_choice = input("Enter your choice: ")
            if transaction_choice == '1':
                transactions = transaction_management.get_all_transactions()
                for transaction in transactions:
                    print(transaction)
            elif transaction_choice == '2':
                start_date = input("Enter start date (YYYY-MM-DD): ")
                end_date = input("Enter end date (YYYY-MM-DD): ")
                transactions = transaction_management.get_all_transactions(start_date, end_date)
                for transaction in transactions:
                    print(transaction)
            else:
                print("Invalid choice.")

        elif choice == '8':
            issued_books = book_management.get_issued_books()
            for book in issued_books:
                print(book)

        elif choice == '9':
            members_to_be_fined = transaction_management.get_members_to_be_fined()
            for member in members_to_be_fined:
                print(f"Member ID: {member[0]}, Name: {member[1]}, Total Fine: {member[2]}")

        elif choice == '10':
            book_id = int(input("Enter book id: "))
            book_management.delete_book(book_id)

        elif choice == '11':
            member_id = int(input("Enter member id: "))
            member_management.delete_member(member_id)

        elif choice == '12':
            member_id = int(input("Enter member id: "))
            amount = float(input("Enter amount to replenish: "))
            member_management.replenish_security_deposit(member_id, amount)

       
        elif choice == '13':
            keyword = input("Enter part of book title or author name: ")
            results = book_management.search_books(keyword)
            if results:
                print("\nSearch Results:")
                print("-" * 60)
                for book in results:
                    print(f"Book ID: {book[0]}, Title: {book[1]}, Author: {book[2]}, Status: {book[3]}")
            else:
                print("No matching books found.")

        elif choice == '14':
             member_id = int(input("Enter Member ID: "))
             member_management.pay_fine(member_id)


         
        elif choice == '15':
            print("Exiting system. Goodbye!")
            break
   

        else:
            print("Invalid choice. Please try again.")

    database.close_connection()

if __name__ == "__main__":
    main()
