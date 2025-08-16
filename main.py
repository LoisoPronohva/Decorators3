import os
from datetime import datetime


def logger(old_function):
    def new_function(*args, **kwargs):
        call_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Получаем имя
        func_name = getattr(old_function, '__qualname__', old_function.__name__)

        try:
            result = old_function(*args, **kwargs)
            log_entry = (
                f"{call_time} - Вызов: {func_name}\n"
                f"Аргументы: args={args}, kwargs={kwargs}\n"
                f"Результат: {result}\n"
                "----------------------------------------\n"
            )
        except Exception as e:
            log_entry = (
                f"{call_time} - Вызов: {func_name}\n"
                f"Аргументы: args={args}, kwargs={kwargs}\n"
                f"Исключение: {type(e).__name__}: {e}\n"
                "----------------------------------------\n"
            )
            raise  #Исключение

        with open('main.log', 'a', encoding='utf-8') as log_file:
            log_file.write(log_entry)

        return result

    return new_function


class FlatIterator:
    @logger
    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.stack = []
        self.current_iterator = iter(list_of_list)

    @logger
    def __iter__(self):
        return self

    @logger
    def __next__(self):
        while True:
            try:
                item = next(self.current_iterator)
            except StopIteration:
                if not self.stack:
                    raise StopIteration
                else:
                    self.current_iterator = self.stack.pop()
                    continue

            if isinstance(item, list):
                self.stack.append(self.current_iterator)
                self.current_iterator = iter(item)
            else:
                return item


@logger
def test_1():
    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):
        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]


if __name__ == '__main__':
    # Очистка лога перед запуском
    if os.path.exists('main.log'):
        os.remove('main.log')

    test_1()