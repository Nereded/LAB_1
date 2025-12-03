"""
Модуль для реализации двусвязного кольцевого списка.

Содержит класс CircularDoublyLinkedList, который предоставляет основные операции
для работы с динамическим списком: инициализация, добавление элементов
в упорядоченном виде, удаление элементов, поиск, печать и очистка.
"""

from dataclasses import dataclass
from typing import Optional
from .nodes import Node


@dataclass
class CircularDoublyLinkedList:
    """
    Двусвязный кольцевой список целых чисел.

    Attributes:
        head (Optional[Node]): Указатель на головной элемент списка
    """
    head: Optional[Node] = None

    def is_empty(self) -> bool:
        """
        Проверяет, является ли список пустым.

        Returns:
            bool: True если список пуст, иначе False
        """
        return self.head is None

    def clear(self):
        """
        Освобождает память, удаляя все узлы списка.

        Удаляет все узлы, освобождая ссылки и позволяя сборщику мусора
        освободить занимаемую ими память.
        """
        if self.is_empty():
            return

        current = self.head.next
        while current and current != self.head:
            next_node = current.next
            current.prev = None
            current.next = None
            current = next_node

        if self.head:
            self.head.prev = None
            self.head.next = None
        self.head = None

    def add_ordered(self, value: int):
        """
        Добавляет элемент в список, сохраняя порядок по возрастанию.

        Args:
            value (int): Значение для добавления

        Notes:
            Алгоритм находит правильную позицию для нового элемента
            и вставляет его, поддерживая кольцевую структуру списка.
        """
        new_node = Node(value)

        if self.is_empty():
            new_node.next = new_node
            new_node.prev = new_node
            self.head = new_node
            return

        if value <= self.head.data:
            last = self.head.prev
            new_node.next = self.head
            new_node.prev = last
            self.head.prev = new_node
            last.next = new_node
            self.head = new_node
            return

        current = self.head.next
        while current != self.head and value > current.data:
            current = current.next

        if current == self.head:
            last = self.head.prev
            last.next = new_node
            new_node.prev = last
            new_node.next = self.head
            self.head.prev = new_node
        else:
            prev_node = current.prev
            prev_node.next = new_node
            new_node.prev = prev_node
            new_node.next = current
            current.prev = new_node

    def remove_all_occurrences(self, value: int):
        """
        Удаляет все вхождения заданного по значению элемента.

        Args:
            value (int): Значение для удаления

        Notes:
            Проходит по всему списку и удаляет все узлы с заданным значением,
            корректно обновляя ссылки соседних узлов.
        """
        if self.is_empty():
            return

        current = self.head
        processed_first = False

        while not processed_first or current != self.head:
            next_node = current.next

            if current.data == value:
                if current == self.head and current.next == self.head:
                    self.head = None
                    return
                elif current == self.head:
                    self.head = next_node

                current.prev.next = current.next
                current.next.prev = current.prev
                current.prev = None
                current.next = None

                if self.is_empty():
                    return

                current = next_node
            else:
                current = next_node

            if not processed_first:
                processed_first = True

            if current == self.head and processed_first:
                break

    def remove_before_value(self, value: int):
        """
        Удаляет узел перед каждым вхождением заданного числа.

        Args:
            value (int): Значение, перед которым нужно удалить узел

        Notes:
            Сначала собирает все узлы для удаления, затем удаляет их.
            Это предотвращает проблемы при одновременном обходе и модификации списка.
        """
        if self.is_empty() or self.head.next == self.head:
            return

        current = self.head
        nodes_to_remove = []
        processed_first = False

        while not processed_first or current != self.head:
            if current.data == value:
                nodes_to_remove.append(current.prev)
            current = current.next
            if not processed_first:
                processed_first = True

        for node in nodes_to_remove:
            if node and node != self.head.prev:
                if node == self.head:
                    self.head = node.next

                node.prev.next = node.next
                node.next.prev = node.prev
                node.prev = None
                node.next = None

    def find(self, value: int) -> Optional[Node]:
        """
        Ищет заданный элемент по значению.

        Args:
            value (int): Значение для поиска

        Returns:
            Optional[Node]: Найденный узел или None, если значение не найдено
        """
        if self.is_empty():
            return None

        current = self.head
        processed_first = False

        while not processed_first or current != self.head:
            if current.data == value:
                return current
            current = current.next
            if not processed_first:
                processed_first = True

        return None

    def print_list(self):
        """
        Печатает элементы списка с их адресами в памяти.

        Формат вывода: значение1(адрес1) <-> значение2(адрес2) <-> ...

        Notes:
            Использует итеративный обход списка без создания временных списков Python.
        """
        if self.is_empty():
            print("Список пуст")
            return

        current = self.head
        processed_first = False

        while not processed_first or current != self.head:
            print(str(current), end="")
            if current.next != self.head:
                print(" <-> ", end="")
            current = current.next
            if not processed_first:
                processed_first = True
        print()

    def __del__(self):
        """
        Деструктор для освобождения памяти при удалении объекта.

        Автоматически вызывается при уничтожении объекта списка,
        гарантируя освобождение всех занятых ресурсов.
        """
        self.clear()
