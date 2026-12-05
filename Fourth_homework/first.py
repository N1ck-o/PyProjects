import re
import os
from collections import defaultdict
from datetime import datetime


#C:\Users\cross\PycharmProjects\MyProject\access.log
#C:\Users\cross\PycharmProjects\MyProject\output.txt
#12/Oct/2025:10:48:52 +0300
#12/Oct/2025:10:56:35 +0300

LOG_PATTERN = re.compile(r'^\S+\s+\S+\s+\S+\s+\[(?P<time>[^]]+)]\s+"[^"]*"\s+(?P<status>\d{3})\s+(?P<size>\d+|-)')
TIME_FORMAT = "%d/%b/%Y:%H:%M:%S %z"


def file_is_correct(input_path, output_path):
    if not os.path.isfile(input_path) or not os.path.isfile(output_path):
        exit('Один из файлов не найден.')
    if os.path.getsize(input_path) == 0:
        exit('Файл логов пустой.')


def analyze_logs(input_path, start_range, end_range):
    total_stats = defaultdict(lambda: {"bytes": 0, "count": 0})
    range_stats = defaultdict(lambda: {"bytes": 0, "count": 0})
    errors = 0
    range_errors = 0
    with open(input_path, "r", encoding="utf-8") as f:
        for line in f:
            match = LOG_PATTERN.match(line)
            if not match:
                continue
            time_log = datetime.strptime(match.group("time"), TIME_FORMAT)
            if start_range <= time_log <= end_range:
                errors, range_errors = read_log(match, total_stats, range_stats, errors, range_errors, 1)
            else:
                errors = read_log(match, total_stats, range_stats, errors, range_errors, 0)
    return total_stats, range_stats, errors, range_errors


def output_write(output_path, total_stats, range_stats, errors, range_errors):
    with open(output_path, "w", encoding="utf-8") as out:
        out.write("Средний размер ответа по коду состояния:\n")
        for status in sorted(total_stats):
            data = total_stats[status]
            avg_size = data["bytes"] / data["count"]
            out.write(f"   Код {status}: {avg_size:.2f} байт (запросов: {data['count']})\n")
        out.write(f"Общее количество ошибок (4XX, 5XX): {errors}\n")
        out.write('За период времени:\n')
        out.write(f"Количество ошибок (4XX, 5XX): {range_errors}\n")
        out.write("Средний размер ответа по коду состояния:\n")
        if range_stats:
            for status in sorted(range_stats):
                data = range_stats[status]
                avg_size = data["bytes"] / data["count"]
                out.write(f"   Код {status}: {avg_size:.2f} байт (запросов: {data['count']})\n")
        else:
            out.write("   За указанный период записей не найдено.\n")


def read_log(elem, total_stats, range_stats, errors, range_errors, in_range):
    status = int(elem.group("status"))
    raw_size = elem.group("size")
    if raw_size == '-':
        size = 0
    else:
        size = int(raw_size)
    if in_range == 1:
        total_stats[status]["bytes"] += size
        total_stats[status]["count"] += 1
        range_stats[status]["bytes"] += size
        range_stats[status]["count"] += 1
        if 400 <= status < 600:
            errors += 1
            range_errors += 1
        return errors, range_errors
    else:
        total_stats[status]["bytes"] += size
        total_stats[status]["count"] += 1
        if 400 <= status < 600:
            errors += 1
        return errors


while True:
    log_path = input("Введите путь к файлу access.log: ").strip()
    output_path = input("Введите путь для сохранения результата (например, output.txt): ").strip()
    t_start = input("Введите начальное время (ДД/Мес/ГГГГ:ЧЧ:ММ:СС +ЧЧММ): ").strip()
    t_end = input("Введите конечное время (ДД/Мес/ГГГГ:ЧЧ:ММ:СС +ЧЧММ): ").strip()
    file_is_correct(log_path, output_path)
    try:
        start_time = datetime.strptime(t_start.strip("[]"), TIME_FORMAT)
        end_time = datetime.strptime(t_end.strip("[]"), TIME_FORMAT)
    except ValueError:
        exit('Формат даты неверный.')
    total_stats, range_stats, errors, range_errors = analyze_logs(log_path, start_time, end_time)
    output_write(output_path, total_stats, range_stats, errors, range_errors)
    print('Ещё раз? (y,n)')
    choise = input().strip().lower()
    if choise == 'y':
        break
    if choise == 'n':
        exit()
