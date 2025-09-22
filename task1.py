import queue

# Створити чергу заявок
request_queue = queue.Queue()
request_counter = 1

def generate_request():
    global request_counter
    request_id = request_counter
    request_queue.put(request_id)
    print(f"Створено заявку {request_id}")
    request_counter += 1

def process_request():
    if not request_queue.empty():
        request = request_queue.get()
        print(f"Обробляється заявка {request}")
    else:
        print("Черга пуста")
        
def test():
    print("Тестування...")
    for i in range(5):
        generate_request()
    for i in range(5):
        process_request()

print("\nКоманди:")
print("1 - Створити заявку")
print("2 - Обробити заявку")
print("3 - показати кількість")
print("4 - test")
print("0 - вийти")
print("==" * 10)

# Головний цикл програми
while True:
    action = input("Введіть команду: ").strip()
    if action == "1":
        generate_request()
    elif action == "2":
        process_request()
    elif action == "3":
        queue_size = request_queue.qsize()
        print(f"У черзі заявок: {queue_size}")
    elif action == "4":
        test()
    elif action == "0":
        break
    else:
        print("Невідома команда, спробуйте ще раз.")