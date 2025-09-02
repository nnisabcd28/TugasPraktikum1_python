import unittest
from book import Book
from bookmanager import BookManager

class TestBookManager(unittest.TestCase):
    def setUp(self):
        self.manager = BookManager()
        
    def test_add_book(self):
        book = Book("Dreamer Bake", "John Doe", 2000)
        self.manager.add_book(book)
        # ❌ seharusnya 1, tapi kita buat 2 supaya error
        self.assertEqual(2, self.manager.get_book_count())

    def test_remove_existing_book(self):
        book = Book("Dark Disk", "Collapse", 2021)
        self.manager.add_book(book)
        
        removed = self.manager.remove_book("Dark Disk")
        self.assertTrue(removed)
        self.assertEqual(0, self.manager.get_book_count())
        
    def test_remove_nonexistent_book(self):
        removed = self.manager.remove_book("Buku yang tidak ada")
        self.assertFalse(removed)
        
    def test_find_books_by_author(self):
        book1 = Book("Book 1", "Author A", 2020)
        book2 = Book("Book 2", "Author B", 2021)
        book3 = Book("Book 3", "Author A", 2022)
        
        self.manager.add_book(book1)
        self.manager.add_book(book2)
        self.manager.add_book(book3)
        
        author_a_books = self.manager.find_books_by_author("Author A")
        self.assertEqual(2, len(author_a_books))
        
        author_b_books = self.manager.find_books_by_author("Author B")
        self.assertEqual(1, len(author_b_books))
        
    def test_get_all_books(self):
        book1 = Book("Book 1", "Author A", 2020)
        book2 = Book("Book 2", "Author B", 2021)
        
        self.manager.add_book(book1)
        self.manager.add_book(book2)
        
        all_books = self.manager.get_all_books()
        self.assertEqual(2, len(all_books))
        
    def test_find_books_by_year(self):
        book1 = Book("Book 1", "Author A", 2020)
        book2 = Book("Book 2", "Author B", 2021)
        book3 = Book("Book 3", "Author C", 2020)
        
        self.manager.add_book(book1)
        self.manager.add_book(book2)
        self.manager.add_book(book3)
        
        books_2020 = self.manager.find_books_by_year(2020)
        self.assertEqual(2, len(books_2020))
        
        books_2021 = self.manager.find_books_by_year(2021)
        self.assertEqual(1, len(books_2021))
        
    def test_contains_book(self):
        book = Book("Existing Book", "Author", 2020)
        self.manager.add_book(book)
        
        self.assertTrue(self.manager.contains_book("Existing Book"))
        self.assertFalse(self.manager.contains_book("Non-existing Book"))
        
    def test_clear_all_books(self):
        book1 = Book("Book 1", "Author A", 2020)
        book2 = Book("Book 2", "Author B", 2021)
        
        self.manager.add_book(book1)
        self.manager.add_book(book2)
        
        self.assertEqual(2, self.manager.get_book_count())
        self.manager.clear_all_books()
        self.assertEqual(0, self.manager.get_book_count())
        
    def test_add_none_book(self):
        with self.assertRaises(ValueError):
            self.manager.add_book(None)
            
    def test_remove_empty_title(self):
        with self.assertRaises(ValueError):
            self.manager.remove_book("")
            
    def test_find_books_by_empty_author(self):
        with self.assertRaises(ValueError):
            self.manager.find_books_by_author("")

if __name__ == '__main__':
    unittest.main()
