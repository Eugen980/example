import os
import hashlib


def file_hash(file_path):
    with open(file_path, "rb") as f:
        file_data = f.read()
        return hashlib.md5(file_data).hexdigest()

def main():
    folder_path = input('Укажите путь к папке: ')


    # Создаем словарь для хранения дубликатов
    duplicates = {}

    # Проходим по всем файлам в папке и сравниваем их размер и хеш
    for dirpath, dirnames, filenames in os.walk(folder_path):
        for filename in filenames:
            file_path = os.path.join(dirpath, filename)
            file_size = os.path.getsize(file_path)
            file_hash_value = file_hash(file_path)

            file_info = (file_size, file_hash_value)

            if file_info in duplicates:
                duplicates[file_info].append(file_path)
            else:
                duplicates[file_info] = [file_path]

    duplicate_found  = False
    for files in duplicates.values():
        if len(files) > 1:
            print("Найдены дубликаты:")
            for file in files:
                print(file)
            print("-------------")
            duplicate_found = True

    if not duplicate_found:
        print('Дубликатов не найдено')
        print("-------------")


if __name__ == '__main__':
    main()