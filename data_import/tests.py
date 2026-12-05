from django.core.files.storage import InMemoryStorage
from django.test import SimpleTestCase

from .models import DataFile


class DataFileSizeTests(SimpleTestCase):
    def test_size_of_missing_file_is_blank(self):
        data_file = DataFile(file="member-files/missing.json")
        data_file.file.storage = InMemoryStorage()

        self.assertEqual(data_file.size, "")
