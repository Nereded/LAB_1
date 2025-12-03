"""
Основной модуль для демонстрации работы двусвязного кольцевого списка.

Создает два экземпляра списка, добавляет в них элементы, демонстрирует
основные операции и выводит результаты.
"""
import random
from linked_list import CircularDoublyLinkedList, union_lists


def main():
    list1 = CircularDoublyLinkedList()
    list2 = CircularDoublyLinkedList()
    print("1. Список 1: ", end="")
    list1.print_list()
    print("Список 2: ", end="")
    list2.print_list()

    print("\n2. Добавление 10 элементов в список 1:")
    for _ in range(10):
        list1.add_ordered(random.randint(0, 100))
    print("Список 1 после добавления: ", end="")
    list1.print_list()

    print("\n3. Добавление 10 элементов в список 2:")
    for _ in range(10):
        list2.add_ordered(random.randint(0, 100))
    print("Список 2 после добавления: ", end="")
    list2.print_list()

    print("\n4. Удаление всех вхождений числа 7 из списка 1:")
    list1.remove_all_occurrences(7)
    print("Список 1 после удаления 7: ", end="")
    list1.print_list()

    print("\n5. Удаление перед вхождением числа 5 в списке 1:")
    list1.remove_before_value(5)
    print("Список 1 после удаления перед 5: ", end="")
    list1.print_list()

    print("\n6. Поиск элемента 8 в списке 1:")
    node = list1.find(8)
    if node:
        print(f"Найден элемент: {node}")
    else:
        print("Элемент не найден")

    print("\n7. Поиск элемента 20 в списке 1:")
    node = list1.find(20)
    if node:
        print(f"Найден элемент: {node}")
    else:
        print("Элемент не найден")

    print("\n8. Объединение списков (элементы из list2 добавляются в list1):")
    print("До объединения:")
    print("Список 1: ", end="")
    list1.print_list()
    print("Список 2: ", end="")
    list2.print_list()

    union_lists(list1, list2)

    print("\nПосле объединения:")
    print("Список 1 (объединенный): ", end="")
    list1.print_list()
    print("Список 2 (донор, не изменился): ", end="")
    list2.print_list()

    print("\n9. Очистка списков:")
    list1.clear()
    list2.clear()
    print("Список 1 после очистки: ", end="")
    list1.print_list()
    print("Список 2 после очистки: ", end="")
    list2.print_list()


if __name__ == "__main__":
    main()
