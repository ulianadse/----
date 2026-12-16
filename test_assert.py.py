import lr_files
import os
import json

def run_assert_tests():
    """Проверка функций с помощью assert."""
    
    # 1. Тестируем логику изменения словаря
    test_dict = {"color": "red"}
    updated_dict = lr_files.update_setting(test_dict, "username", "Ivan")
    assert updated_dict == {"color": "red", "username": "Ivan"}, "Ошибка обновления словаря"
    
    # 2. Тестируем чтение и запись (создаем временные файлы)
    test_in = "test_settings_in.json"
    test_out = "test_settings_out.json"
    
    # Создаем временный файл с исходными настройками
    with open(test_in, 'w', encoding='utf-8') as f:
        json.dump({"theme": "dark"}, f)
        
    loaded_data = lr_files.load_settings(test_in)
    assert loaded_data == {"theme": "dark"}, "Ошибка чтения JSON"
    
    # Добавляем настройку и сохраняем
    new_data = lr_files.update_setting(loaded_data, "font_size", 14)
    res_msg = lr_files.save_settings(test_out, new_data)
    assert res_msg == "Настройки успешно сохранены", "Ошибка сообщения о сохранении"
    
    # Проверяем, что данные записались корректно
    with open(test_out, 'r', encoding='utf-8') as f:
        saved_data = json.load(f)
        assert saved_data == {"theme": "dark", "font_size": 14}, "Ошибка сохранения JSON"
        
    # Проверяем обработку отсутствующего файла
    assert lr_files.load_settings("non_existent_file.json") == {}, "Ошибка обработки отсутствующего файла"

    # Удаляем временные файлы после проверки
    if os.path.exists(test_in): os.remove(test_in)
    if os.path.exists(test_out): os.remove(test_out)
    
    print("Все assert-тесты успешно пройдены!")

if __name__ == "__main__":
    run_assert_tests()