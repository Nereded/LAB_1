"""
Модуль для операции объединения двух двусвязных кольцевых списков.

Содержит функцию union_lists, которая добавляет элементы из одного списка
в другой с сохранением порядка по возрастанию, не изменяя список-донор.
"""

from .circular_doubly_linked_list import CircularDoublyLinkedList


def union_lists(target_list: CircularDoublyLinkedList, donor_list: CircularDoublyLinkedList):
    """
    Объединяет два списка, добавляя элементы из donor_list в target_list с сохранением порядка.

    Args:
        target_list (CircularDoublyLinkedList): Список, в который добавляются элементы
        donor_list (CircularDoublyLinkedList): Список-донор, из которого берутся элементы

    Notes:
        - Donor_list остается неизменным после операции

    """
    if donor_list.is_empty():
        return

    current = donor_list.head
    processed_first = False

    while not processed_first or current != donor_list.head:
        target_list.add_ordered(current.data)
        current = current.next
        if not processed_first:
            processed_first = True
