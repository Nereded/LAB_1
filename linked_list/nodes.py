"""
Модуль для определения структуры узла двусвязного кольцевого списка.

Содержит класс Node, который представляет собой элемент списка
с целочисленным значением и ссылками на предыдущий и следующий узлы.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Node:
    """
    Узел двусвязного кольцевого списка.

    Attributes:
        data (int): Целочисленное значение узла
        next (Optional[Node]): Ссылка на следующий узел
        prev (Optional[Node]): Ссылка на предыдущий узел
    """
    data: int
    next: Optional['Node'] = None
    prev: Optional['Node'] = None

    def __str__(self) -> str:
        """
        Возвращает строковое представление узла с его адресом.

        Returns:
            str: Строка вида "значение(адрес_в_памяти)"
        """
        return f"{self.data}({id(self)})"
