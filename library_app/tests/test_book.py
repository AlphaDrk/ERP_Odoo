from odoo.tests.common import TransactionCase
import logging

_logger = logging.getLogger(__name__)


class TestBook(TransactionCase):
    def setUp(self, *args, **kwargs):
        super().setUp(*args, **kwargs)
        user_admin = self.env.ref("base.user_admin")
        self.env = self.env(user=user_admin)
        self.Book = self.env["library.book"]
        self.book1 = self.Book.create(
            {"name": "Odoo Development Essentials", "isbn": "978-1-78439-279-6"}
        )

    def test_book_create(self):
        """New Books are active by default"""
        self.assertEqual(self.book1.active, True)
        _logger.info("✅ Test test_book_create: La création d'un livre a réussi")


    def test_check_isbn(self):
        """Check valid ISBN"""
        self.assertTrue(self.book1._check_isbn())
        _logger.info("✅ Test test_check_isbn: Vérification de l'ISBN effectuée")
