import unittest
import lr_files
import os
import json

class TestSettingsOperations(unittest.TestCase):

    def test_update_setting(self):
        # Проверка чистой логики
        self.assertEqual(lr_files.update_setting({}, "key", "val"), {"key": "val"})
        self.assertEqual(lr_files.update_setting({"a": 1}, "b", 2), {"a": 1, "b": 2})

    def test_load_and_save(self):
        # Проверка логики с помощью временных файлов
        test_in = "unit_test_in.json"
        test_out = "unit_test_out.json"
        
        with open(test_in, 'w', encoding='utf-8') as f:
            json.dump({"user": "admin"}, f)
            
        # Чтение
        data = lr_files.load_settings(test_in)
        self.assertEqual(data, {"user": "admin"})
        
        # Запись
        data["status"] = "active"
        msg = lr_files.save_settings(test_out, data)
        self.assertEqual(msg, "Настройки успешно сохранены")
        
        with open(test_out, 'r', encoding='utf-8') as f:
            saved = json.load(f)
            self.assertEqual(saved, {"user": "admin", "status": "active"})
            
        # Уборка
        if os.path.exists(test_in): os.remove(test_in)
        if os.path.exists(test_out): os.remove(test_out)

if __name__ == '__main__':
    unittest.main()