import unittest
import main3

class TestFileFunctions(unittest.TestCase):

    def test_get_extension(self):
        self.assertEqual(main3.get_extension("document.txt"), ".txt")
        self.assertEqual(main3.get_extension("archive.tar.gz"), ".gz")
        self.assertEqual(main3.get_extension("C:/Folder/file.exe"), ".exe")
        self.assertEqual(main3.get_extension("no_extension"), "")
        self.assertEqual(main3.get_extension("folder.with.dot/file"), "")

    def test_get_filename(self):
        self.assertEqual(main3.get_filename("document.txt"), "document")
        self.assertEqual(main3.get_filename("archive.tar.gz"), "archive.tar")
        self.assertEqual(main3.get_filename("C:/Folder/file.exe"), "file")
        self.assertEqual(main3.get_filename("no_extension"), "no_extension")
        self.assertEqual(main3.get_filename("folder.with.dot/file"), "file")

if __name__ == "__main__":
    unittest.main()