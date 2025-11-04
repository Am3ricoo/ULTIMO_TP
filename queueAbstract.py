from abc import ABC, abstractmethod
from typing import Any


class QueueAbstract(ABC):
        @abstractmethod        
        def __len__(self) -> int:
                """Devuelve el número de elementos en la estructura.
                Returns:
                        int: entero que indica la cantidad actual de elementos almacenados en la estructura. 
                """
                pass

        @abstractmethod                
        def __str__(self) -> str:
                """Concatena en un único string todos los elementos almacenados en la fila/cola.
                Returns:
                        str: string con todos los elementos que contiene la estructura.
                """
                pass
                
        @abstractmethod
        def is_empty(self) -> bool:
                """Indica si la cola está vacía
                Returns:
                        bool: True si la cola está vacía, False en caso contrario
                """
                pass
        
        @abstractmethod        
        def first(self) -> Any:
                """Devuelve (sin quitar) el elemento ubicado en el frente de la cola."
                Raises:
                        Exception: Arroja excepción si la estructura está vacía.
                Returns:
                        Any: Devuelve el elemento más antigüo en orden de inserción.
                """
                pass
        
        @abstractmethod        
        def dequeue(self) -> Any:
                """Remueve y devuelve el primer elemento de la cola.
                Returns:
                        Any: valor ubicado en el frente de la estructura.
                """
                pass
        
        @abstractmethod        
        def enqueue(self, elem: Any) -> None:
                """Agrega un elemento al final de la estructura.
                Args:
                        elem (Any): Nuevo elemento al final de la estructura.
                Raises:
                        Exception: Arroja excepción si la estructura está llena.
                """
                pass