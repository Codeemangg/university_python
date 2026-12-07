import os
from datetime import datetime


def file_exists(file):
    if not os.path.isfile(file):
        raise FileNotFoundError("Такого файла нет")
    if not os.path.splitext(file)[1] == ".log":
        raise FileNotFoundError("Файл без расширения log")
    return True


def read_file(file):
    with open(file, "r") as f:
        return [line.split() for line in f]


def output_file(answer):
    with open("output.txt", "a") as f:
        f.write(f"{answer}\n")


def match_access_and_output(readed_file):
    access_lines = [" ".join(line) for line in readed_file]
    with open("output.txt", "r") as f:
        output_lines = f.readlines()[2:]
    for line_output in output_lines:
        if line_output.rstrip("\n") not in access_lines:
            raise ValueError("Строки в ответе не совпадают с файлом")
    return True


def average_size_of_code(readed_file):
    size_of_codes = {}
    average_of_codes = {}
    for file in readed_file:
        if len(file) >= 10 and file[9].isdigit():
            size_of_codes.setdefault(file[8], []).append(int(file[9]))
    for code in size_of_codes:
        average_of_codes[code] = sum(size_of_codes[code]) / len(size_of_codes[code])
    return average_of_codes


def count_of_errors(readed_file):
    errors = 0
    for file in readed_file:
        if len(file) >= 9 and file[8].isdigit() and 400 <= int(file[8]) <= 599:
            errors += 1
    return errors


def timeline_statistics(readed_file):
    InTime = []
    start, end = timeline.split(" - ")
    start = datetime.strptime(start, time_format)
    end = datetime.strptime(end, time_format)
    if start > end:
        raise ValueError("Время начала больше времени конца")
    for file in readed_file:
        if len(file) >= 5:
            current_time = datetime.strptime(f"{file[3]} {file[4]}".strip("[]"), time_format)
            if start <= current_time <= end:
                InTime.append(" ".join(file))
    return InTime


time_format = "%d/%b/%Y:%H:%M:%S %z"

filename = input("Введите путь файла \"access.log\": ")

try:
    if file_exists(filename):
        readed_file = read_file(filename)
        timeline = input("Введите начало и конец временного промежутка через \" - \" : ")
        size_of_codes = average_size_of_code(readed_file)
        errors = count_of_errors(readed_file)
        InTime = timeline_statistics(readed_file)
except FileNotFoundError as e:
    print(f'Error: {e}')
except ValueError:
    print("Error: Неверный формат времени")
else:
    open("output.txt", "w").close()
    output_file(size_of_codes)
    output_file(errors)
    output_file("\n".join(InTime))
    print(match_access_and_output(readed_file))
