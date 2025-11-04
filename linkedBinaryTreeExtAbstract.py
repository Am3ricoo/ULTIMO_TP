from abc import ABC, abstractmethod
from typing import Any, List, Iterable
from data_structures import BinaryTreeNode


class LinkedBinaryTreeExtAbstract(ABC):
        """Conjunto de métodos adicionales a LinkedBinaryTree"""
        @abstractmethod
        def hojas(self) -> List[Any]:
                """Devuelve los elementos de los nodos que no tienen ningún hijo.
                Returns:
                        List[Any]: lista formada por los elementos de los nodos hoja.
                """
                pass
        @abstractmethod
        def nivel(self, nivel: int) -> Iterable[BinaryTreeNode]:
                """Devuelve los nodos que se encuentran en el nivel indicado.
                Args:
                        nivel (int): nivel del árbol.
                Returns:
                        Iterable[BinaryTreeNode]: iterador que recorre los nodos del nivel indicado.
                """
                pass
        @abstractmethod
        def __eq__(self, other: object) -> bool:
                """Indica si dos árboles son iguales.
                Args:
                        other (object): otro árbol.
                Returns:
                        bool: True si los árboles son iguales, False en caso contrario.
                """
                pass