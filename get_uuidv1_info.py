import uuid
from datetime import datetime

# Вставьте сюда UUID v1, который хотите разобрать
target_uuid_str = "dc22ce76-14ff-11f1-b993-0242ac10001f" 
u = uuid.UUID(target_uuid_str)

if u.version != 1:
    print(f"Это UUID версии {u.version}. Разбор времени работает только для v1.")
else:
    # 1. Извлекаем MAC-адрес (Node ID)
    # Форматируем число в привычный вид XX:XX:XX:XX:XX:XX
    node_hex = hex(u.node)[2:].zfill(12)
    mac_address = ":".join(node_hex[i:i+2] for i in range(0, 12, 2))

    # 2. Извлекаем Timestamp
    # В UUID v1 время считается в 100-наносекундных интервалах с 15 октября 1582 года
    uuid_time = u.time
    # Переводим в Unix timestamp (секунды с 1970 года)
    unix_ts = (uuid_time - 0x01B21DD213814000) / 1e7
    readable_time = datetime.fromtimestamp(unix_ts).strftime('%Y-%m-%d %H:%M:%S.%f')

    # 3. Извлекаем Clock Sequence
    clock_seq = u.clock_seq

    print(f"--- Анализ UUID v1 ---")
    print(f"Full UUID: {u}")
    print(f"Дата создания: {readable_time}")
    print(f"MAC-адрес:    {mac_address.upper()}")
    print(f"Clock Seq:      {clock_seq}")