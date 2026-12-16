import sys
from timeit import default_timer as timer


class TreeNode:
    def __init__(self, data):
        self.data = data
        self.children = []
        self.parent = None

    def add_child(self, child):
        child.parent = self
        self.children.append(child)

    def get_level(self):
        level = 0
        p = self.parent
        while p:
            level += 1
            p = p.parent
        return level

    def print_tree(self):
        spaces = ' ' * self.get_level()
        prefix = spaces + "|--" if self.parent else ''
        print(prefix + self.data)
        if self.children:
            for child in self.children:
                child.print_tree()


general_book_list = []


class Category(TreeNode):
    def __init__(self, data):
        super().__init__(data)
        self.books = []

    def search_category(self, name):
        find = None
        if self.data == name:
            return self
        else:
            for child in self.children:
                x = child.search_category(name)
                if x is not None:
                    find = x
            return find

    def add_sub_category(self, its_category_name, sub_category_name):
        x = self.search_category(its_category_name)
        if x is not None:
            x.add_child(Category(sub_category_name))
            print(f"\nSubcategory ({sub_category_name}) was successfully added to category ({its_category_name}).\n")
        else:
            print("\nDidn't find such category !!!\n")

    def add_book(self, book_name, writer, price, category_of_book):
        x = self.search_category(category_of_book)
        if x is not None:
            book = Book(book_name, writer, price)
            general_book_list.append(book)
            x.books.append(book)
            print(f"\nBook ({book_name}) was successfully added to category ({category_of_book}).\n")
        else:
            print("\nDidn't find such category !!!\n")

    def all_books(self):
        books = list(self.books)
        for child in self.children:
            books += child.all_books()
        return books

    def delete_category(self, name):
        x = self.search_category(name)
        if x is not None and x.parent is None:
            print("\nThe root category can't be deleted !!!\n")
        elif x is not None:
            x.parent.children.remove(x)
            for book in x.all_books():
                general_book_list.remove(book)
            print(f"\nCategory {name} was successfully deleted.\n")
        else:
            print("\nDidn't find such category !!!\n")

    def delete_book(self, book_name, category_name):
        x = self.search_category(category_name)
        if x is not None:
            for book in x.books:
                if book.name == book_name:
                    x.books.remove(book)
                    general_book_list.remove(book)
                    print(f"\nBook {book_name} was successfully deleted from category {category_name}.\n")
                    break
            else:
                print("\nDidn't find such book !!!\n")
        else:
            print("\nDidn't find such category !!!\n")

    def show_category_books(self, name):
        x = self.search_category(name)
        if x is not None:
            for book in x.books:
                print("{Name: " + book.name + " | " +
                      "Author: " + book.writer_name +
                      " | " + "Price: " + book.price + "}")
        else:
            print("\nDidn't find such category !!!\n")


class Book:
    def __init__(self, name, writer_name, price):
        self.name = name
        self.writer_name = writer_name
        self.price = price


root = Category("Library")


def add_category(category_name):
    new_category = Category(category_name)
    root.add_child(new_category)
    print(f"\nCategory {category_name} was successfully added.\n")


###########################################################
class Order(Book):
    def __init__(self, time, name, writer_name, price):
        super().__init__(name, writer_name, price)
        self.time = time


class Max_Heap:
    def __init__(self, arr=[]):
        self.arr = arr

    def heapify(self, arr, n, i):
        parent = int(((i - 1) / 2))
        if len(arr) > 0:
            if compare(arr[i], arr[parent]):
                arr[i], arr[parent] = arr[parent], arr[i]
                self.heapify(arr, n, parent)

    def insert(self, arr, key, n):
        n += 1
        arr.append(key)
        self.heapify(arr, n, n - 1)

    def printArr(self, arr, n):
        for i in range(n):
            print(arr[i].name + arr[i].price + "/")


list_of_orders = []
m = Max_Heap(list_of_orders)


def ordering(order):
    m.insert(list_of_orders, order, len(list_of_orders))


def compare(ch, p):
    if int(ch.price) > int(p.price):
        return True
    elif int(ch.price) == int(p.price):
        if ch.time > p.time:
            return True
    return False


def show_the_list():
    m.printArr(list_of_orders, len(list_of_orders))


########################################################################################
if __name__ == '__main__':
    choice = 0
    while choice != 12:
        print("=== Welcome ===")
        print('1. Add a Category')
        print('2. Add a Subcategory')
        print('3. Add a Book')
        print('4. Delete a Category')
        print('5. Delete a Book')
        print('6. List of Books')
        print('7. Search a Book')
        print('8. List of Books from a Specific Category')
        print('9. Order a Book')
        print('10. List of Orders')
        print('11. Show the Library')
        print('12. Quit')
        try:
            choice = int(input())
        except ValueError:
            print("\nEnter a number from 1 to 12 !!!\n")
            continue
        if choice == 1:
            category_name = input("Enter the name of category : ")
            add_category(category_name)
        elif choice == 2:
            sub_category_name = input("Enter the name of subcategory : ")
            its_category_name = input("Enter the name of category : ")
            root.add_sub_category(its_category_name, sub_category_name)
        elif choice == 3:
            book_name = input("Enter the name of book : ")
            writer = input("Enter author : ")
            price = input("Enter the price : ")
            category_of_book = input("Enter the name of category : ")
            if not price.isdecimal():
                print("\nThe price must be a whole number !!!\n")
                continue
            root.add_book(book_name, writer, price, category_of_book)
        elif choice == 4:
            category_name = input("Enter the name of category : ")
            root.delete_category(category_name)
        elif choice == 5:
            book_name = input("Enter the name of the book : ")
            category_name = input("Enter the name of category : ")
            root.delete_book(book_name, category_name)
        elif choice == 6:
            for book in general_book_list:
                print("{Name: " + book.name +
                      " | " + "Author: " +
                      book.writer_name + " | " +
                      "Price: " + book.price + "}")
        elif choice == 7:
            book_name = input("Enter the name of the book : ")
            found = [book for book in general_book_list if book.name == book_name]
            for book in found:
                print('found!')
                print("{Name: " + book.name + " | " + "Author: " + book.writer_name +
                      " | " + "Price: " + book.price + "}")
            if not found:
                print('not found!')
        elif choice == 8:
            category_name = input("Enter the category of the book : ")
            root.show_category_books(category_name)
        elif choice == 9:
            book_name = input("Enter the name of the book : ")
            for i in general_book_list:
                if i.name == book_name:
                    order = Order(timer(), i.name, i.writer_name, i.price)
                    ordering(order)
        elif choice == 10:
            show_the_list()

        elif choice == 11:
            root.print_tree()
        elif choice == 12:
            sys.exit()


