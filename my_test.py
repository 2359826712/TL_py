from datetime import datetime

# 获取当前时间的datetime对象
now = datetime.now()

# 获取毫秒数（取微秒的前三位）
milliseconds = now.microsecond // 1000

# 如果你需要当前时间的完整表示，包括毫秒
formatted_time = now.strftime('%Y-%m-%d %H:%M:%S')
formatted_time_with_milliseconds = f"{formatted_time}.{milliseconds:03d}"

print(milliseconds)
print(formatted_time_with_milliseconds)