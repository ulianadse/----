def get_extension(path):
    dot_index = path.rfind('.')
    if dot_index == -1 or dot_index < path.rfind('/') or dot_index < path.rfind('\\'):
        return ""
    return path[dot_index:]

def get_filename(path):
    slash_index = max(path.rfind('/'), path.rfind('\\'))
    file_with_ext = path[slash_index + 1:]
    dot_index = file_with_ext.rfind('.')
    if dot_index == -1:
        return file_with_ext
    return file_with_ext[:dot_index]

def main():
    print("--- Анализ пути к файлу ---")
    path = input("Введите путь к файлу: ")
    
    if not path:
        print("Путь не может быть пустым.")
        return

    ext = get_extension(path)
    filename = get_filename(path)
    
    print(f"\nРасширение файла: {ext if ext else 'отсутствует'}")
    print(f"Имя файла без расширения: {filename}")

if __name__ == "__main__":
    main()