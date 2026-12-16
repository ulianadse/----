import main3

def run_assert_tests():
    """Тестирование всех функций с помощью оператора assert."""
    
    # Тесты для get_extension
    assert main3.get_extension("document.txt") == ".txt", "Ошибка: неверное расширение txt"
    assert main3.get_extension("archive.tar.gz") == ".gz", "Ошибка: неверное расширение для двойного расширения"
    assert main3.get_extension("C:/Folder/file.exe") == ".exe", "Ошибка: неверное расширение с прямыми слешами"
    assert main3.get_extension("no_extension") == "", "Ошибка: файл без расширения должен возвращать пустую строку"
    assert main3.get_extension("folder.with.dot/file") == "", "Ошибка: точка в имени папки не является расширением"
    
    # Тесты для get_filename
    assert main3.get_filename("document.txt") == "document", "Ошибка: неверное имя файла txt"
    assert main3.get_filename("archive.tar.gz") == "archive.tar", "Ошибка: неверное имя файла для двойного расширения"
    assert main3.get_filename("C:/Folder/file.exe") == "file", "Ошибка: неверное имя файла с прямыми слешами"
    assert main3.get_filename("no_extension") == "no_extension", "Ошибка: файл без расширения должен возвращать свое полное имя"
    assert main3.get_filename("folder.with.dot/file") == "file", "Ошибка: точка в имени папки не должна влиять на имя файла"
    
    print("Все assert-тесты успешно пройдены!")

if __name__ == "__main__":
    run_assert_tests()