from queueAbstract import QueueAbstract


class StackBasedQueue(QueueAbstract):
    def __init__(self):
        self.stack_in = []
        self.stack_out = []

    def __len__(self) -> int:
        return len(self.stack_in) + len(self.stack_out)

    def __str__(self) -> str:
        out_elements = self.stack_out[::-1]
        in_elements = self.stack_in
        all_elements = out_elements + in_elements
        return ' <- '.join(map(str, all_elements))

    def is_empty(self) -> bool:
        return len(self) == 0

    def first(self):
        if self.is_empty():
            raise Exception("Queue is empty")
        if not self.stack_out:
            while self.stack_in:
                self.stack_out.append(self.stack_in.pop())
        return self.stack_out[-1]

    def dequeue(self):
        if self.is_empty():
            raise Exception("Queue is empty")
        if not self.stack_out:
            while self.stack_in:
                self.stack_out.append(self.stack_in.pop())
        return self.stack_out.pop()

    def enqueue(self, elem) -> None:
        self.stack_in.append(elem)

if __name__ == "__main__":
    print("PRUEBAS DE StackBasedQueue\n")

    q = StackBasedQueue()

    print("Cola vacía al inicio:")
    print("Cola:", q)
    print("Tamaño:", len(q))
    print("-" * 40)

    print("Agregamos elementos")
    q.enqueue(10)
    q.enqueue(20)
    q.enqueue(30)
    q.enqueue(40)
    print("Cola después", q)
    print("Tamaño:", len(q))
    print("-" * 40)

    print("primer elemento:")
    print("Primero:", q.first())
    print("Cola actual:", q)
    print("-" * 40)

    print("Quitamos elementos:")
    print("Elemento quitado:", q.dequeue())
    print("Cola actual:", q)
    print("-" * 40)

    print("Desencolamos todo:")
    while not q.is_empty():
        print("Sacando:", q.dequeue(), "→ Cola:", q)

    print("Está vacía", q.is_empty())
