"""
TASK: Create a Library class.

Requirements:
1. The class should track available books (list).
2. Provide a method to add new books to the library.
3. Provide a method for users to borrow books.
   - Remove the borrowed book from available list.
   - Store borrowed books with user info.
4. Provide a method for returning borrowed books.
5. Provide a method to show all available books.

Example Usage:
    lib = Library()
    lib.add_book("Python 101")
    lib.add_book("Data Science Handbook")
    lib.borrow_book("Alice", "Python 101")
    print(lib.show_available_books())  # ["Data Science Handbook"]
    lib.return_book("Alice")
    print(lib.show_available_books())  # ["Data Science Handbook", "Python 101"]
"""

class Library:
     books =["Long_island", "Rich dad poor dad", "Murder mysteries"]
     borrowed = {"solomon":"Basic Math"}
     def Add(self, book_name):
          available = True
          for book in self.books:
               if book == book_name:
                    return f"{name} exists in the library already"
          if available == True:
               self.books.append(book_name)
               return self.books

     
     def Borrow(self, name, book_name):
          for book in self.books:
               if book == book_name:
                    self.borrowed[name]=book_name
                    self.books.remove(book_name)
                    
                    return f"{name} borrowed {book_name} from the library"

     def display(self):
          return self.books
lib = Library()
