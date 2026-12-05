import os
import shutil
import tempfile


def archive_size(archive_path):
    total_size = 0
    with tempfile.TemporaryDirectory() as temp_dir:
        shutil.unpack_archive(archive_path, temp_dir)
        for root, dirs, files in os.walk(temp_dir):
            for filename in files:
                file_path = os.path.join(root, filename)
                if os.path.isfile(file_path):
                    total_size += os.path.getsize(file_path)
    return total_size


while True:
    path = input("Введите путь к архиву: ").strip()
    try:
        size_bytes = archive_size(path)
        print(f"Суммарный размер файлов: {size_bytes} байт")
    except shutil.ReadError or FileNotFoundError:
        print("Архив не поддерживается или отсутствует.")
    while True:
        print('Ещё раз? (y,n)')
        choise = input().strip().lower()
        if choise == 'y':
            break
        if choise == 'n':
            exit()
