import os
import shutil


def file_exists(*files):
    for file in files:
        if not os.path.isfile(file):
            raise FileNotFoundError("Такого файла нету")

    return True


def file_archive(*files, format='zip'):
    name = os.path.splitext(os.path.basename(files[0]))[0]
    full_path = os.path.join(".", name)
    if os.path.exists(full_path):
        shutil.rmtree(full_path)
    os.makedirs(name, exist_ok=True)
    for file in files:
        shutil.copy(file, full_path)
    full_archive_path = shutil.make_archive(name, format, full_path)

    return full_archive_path


def unpack_archive(file):
    folder_name = f'unpack_{os.path.splitext(os.path.basename(file))[0]}'
    unpack_archive_path = os.path.join(".", folder_name)
    if os.path.exists(unpack_archive_path):
        shutil.rmtree(unpack_archive_path)
    shutil.unpack_archive(file, unpack_archive_path)

    return unpack_archive_path


def size_of_dir(file):
    total_size = 0
    for root, dirs, files in os.walk(file):
        for file in files:
            total_size += os.path.getsize(os.path.join(root, file))

    return total_size


filename = input("Введите пути файла через , : ").split(", ")

try:
    if file_exists(*filename):
        archive_path = file_archive(*filename)
        unarchive_path = unpack_archive(archive_path)
        print(f'{size_of_dir(unarchive_path)} байт')
except FileNotFoundError as e:
    print(f'Error: {e}')
