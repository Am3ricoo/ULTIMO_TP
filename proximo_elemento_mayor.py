from data_structures import LinkedStack

def proximo_elemento_mayor(arr):
    stack = LinkedStack()
    resultado = [-1] * len(arr)

    for i in range(len(arr) - 1, -1, -1):
        while not stack.is_empty() and stack.top() <= arr[i]:
            stack.pop()

        if not stack.is_empty():
            resultado[i] = stack.top()

        stack.push(arr[i])

    return resultado

if __name__ == "__main__":
    
    arr1 = [1, 3, 2, 4]
    print("Entrada:", arr1)
    print("Salida:", proximo_elemento_mayor(arr1))

    arr2 = [6, 8, 0, 1, 3]
    print("Entrada:", arr2)
    print("Salida:", proximo_elemento_mayor(arr2))

    arr3 = [10, 5, 2]
    print("Entrada:", arr3)
    print("Salida:", proximo_elemento_mayor(arr3))
