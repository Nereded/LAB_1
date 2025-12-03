"""
Пакет для работы с двусвязным кольцевым списком.

Этот пакет предоставляет реализацию двусвязного кольцевого списка целых чисел
с операциями добавления в упорядоченном виде, удаления, поиска и объединения.
"""

from .nodes import Node
from .circular_doubly_linked_list import CircularDoublyLinkedList
from .union_operation import union_lists

__all__ = ['Node', 'CircularDoublyLinkedList', 'union_lists']
