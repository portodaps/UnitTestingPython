import unittest
from book import Book
from book_manager import BookManager

class BookManagerTestCase(unittest.TestCase):
    def setUp(self):
        self.manager = BookManager()

    def test_add_single_book(self):
        # Menambahkan 1 buku valid
        novel = Book("struktur data", "dian", 2020)
        self.manager.add_book(novel)
        self.assertEqual(self.manager.get_book_count(), 1)

    def test_remove_book_success(self):
        # Menghapus buku yang ada
        ref = Book("sistem operasi", "rahmat", 2021)
        self.manager.add_book(ref)

        status = self.manager.remove_book("sistem operasi")
        self.assertTrue(status)
        self.assertEqual(self.manager.get_book_count(), 0)

    def test_search_by_author(self):
        # Cari buku berdasarkan penulis
        b1 = Book("python keren", "agus", 2009)
        b2 = Book("java ganteng", "agus", 2010)
        self.manager.add_book(b1)
        self.manager.add_book(b2)

        found = self.manager.find_books_by_author("agus")
        self.assertEqual(len(found), 2)
        self.assertIn(b1, found)
        self.assertIn(b2, found)

    def test_search_by_year(self):
        # Cari buku berdasarkan tahun
        b1 = Book("algoritma", "tono", 2005)
        b2 = Book("pemodelan", "yuni", 2006)
        self.manager.add_book(b1)
        self.manager.add_book(b2)

        result = self.manager.find_books_by_years(2006)
        self.assertEqual(len(result), 1)
        self.assertIn(b2, result)

    def test_list_all_books(self):
        # Mendapatkan semua buku
        b1 = Book("ekonomi", "rina", 2012)
        b2 = Book("akuntansi", "bima", 2013)
        self.manager.add_book(b1)
        self.manager.add_book(b2)

        all_books = self.manager.get_all_books()
        self.assertEqual(len(all_books), 2)
        self.assertIn(b1, all_books)
        self.assertIn(b2, all_books)

    def test_clear_all(self):
        # Menghapus semua buku
        b1 = Book("geografi", "indra", 2011)
        b2 = Book("sejarah", "sari", 2012)
        self.manager.add_book(b1)
        self.manager.add_book(b2)

        self.manager.clear_all_books()
        self.assertEqual(self.manager.get_book_count(), 0)

if __name__ == '__main__':
    unittest.main()
