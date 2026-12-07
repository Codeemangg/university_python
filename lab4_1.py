import os
from re import fullmatch
from datetime import datetime


def file_exists(file):
    if not os.path.isfile(file):
        raise FileNotFoundError("Такого файла нету")
    if not os.path.splitext(file)[1] == ".log":
        raise FileNotFoundError("Файл без расширения log")
    return True


def read_file(file, function):
    with open(file, "r") as f:
        for line in f:
            function(line.split())


def output_file(answer):
    with open("output.txt", "a") as f:
        f.write(f"{answer}\n")


def average_size_of_code(file):
    if len(file) >= 10 and file[9].isdigit():
        codes.append(int(file[9]))


def count_of_errors(file):
    if len(file) >= 9 and fullmatch(r"[45]\d{2}", file[8]):
        errors[0] += 1


def timeline_statistics(file):
    start, end = timeline.split(" - ")
    start = datetime.strptime(start, time_format)
    end = datetime.strptime(end, time_format)
    if len(file) >= 4:
        current_time = datetime.strptime(file[3].strip("[]"), time_format)
        if start <= current_time <= end:
            InTime.append(" ".join(file))


codes = []
errors = [0]
InTime = []
time_format = "%d/%b/%Y:%H:%M:%S"

filename = input("Введите путь файла: ")

try:
    if file_exists(filename):
        timeline = input("Введите начало и конец временного промежутка через - : ")
        read_file(filename, average_size_of_code)
        read_file(filename, count_of_errors)
        read_file(filename, timeline_statistics)
except FileNotFoundError as e:
    print(f'Error: {e}')
except ValueError:
    print("Error: Неверный формат времени")

if codes:
    open("output.txt", "w").close()
    output_file(sum(codes) / len(codes))
    output_file(errors[0])
    output_file("\n".join(InTime))
else:
    exit("Пустой список")

