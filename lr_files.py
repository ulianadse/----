import json

def load_settings(filename):
    """Загружает настройки из JSON-файла и возвращает словарь."""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            result = json.load(f)
            return result
    except FileNotFoundError:
        return {} # Если файла нет, возвращаем пустой словарь

def save_settings(filename, settings):
    """Сохраняет словарь с настройками в JSON-файл."""
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(settings, f, ensure_ascii=False, indent=4)
    result = "Настройки успешно сохранены"
    return result

def update_setting(settings, key, value):
    """Изменяет или добавляет настройку в словаре."""
    settings[key] = value
    result = settings
    return result

def main():
    """Главная часть программы."""
    filename = "settings.json"
    print("--- Программа настроек ---")
    
    # 1. Загрузка
    settings = load_settings(filename)
    print(f"Текущие настройки: {settings}")
    
    # 2. Изменение
    print("\nВведите новые настройки (оставьте пустым, чтобы пропустить):")
    bg_color = input("Цвет фона (например, white, black): ")
    if bg_color:
        settings = update_setting(settings, "background_color", bg_color)
        
    username = input("Имя пользователя: ")
    if username:
        settings = update_setting(settings, "username", username)
    
    # 3. Сохранение
    result = save_settings(filename, settings)
    print(f"\n{result}")

if __name__ == "__main__":
    main()