"""
TASK: Create a ContactBook class.

Requirements:
1. Store contacts in a dictionary (name → phone number).
2. Provide a method to add new contacts.
3. Provide a method to delete contacts.
4. Provide a method to search for a contact by name.
5. Provide a method to show all contacts.

Example Usage:
    book = ContactBook()
    book.add_contact("Alice", "08012345678")
    print(book.search_contact("Alice"))  # "08012345678"
"""

class ContactBook:
     contacts = {"A":{"name":"Alice", "number":708333}}
     

     def add(self, name, num):
          key = name[0].upper()
          self.contacts[key] = {"name":name, "number":num}
          return self.contacts
     
     def dele(self, name):
          for contact in self.contacts:
               if self.contacts[contact]["name"] == name:
                    print(f"You deleted {self.contacts[contact]}")
                    del self.contacts[contact]
                    return self.contacts

     def search(self, name):
          for contact in self.contacts:
               if self.contacts[contact]["name"] == name:
                    return self.contacts[contact]

contact = ContactBook()
