from data_structures import BinaryTreeNode
from linkedBinaryTreeExt import LinkedBinaryTreeExt

# --- Creación de los nodos ---
nodo_a = BinaryTreeNode('A')
nodo_b = BinaryTreeNode('B')
nodo_c = BinaryTreeNode('C')
nodo_d = BinaryTreeNode('D')
nodo_f = BinaryTreeNode('F')
nodo_g = BinaryTreeNode('G')
nodo_h = BinaryTreeNode('H')
nodo_i = BinaryTreeNode('I')
nodo_k = BinaryTreeNode('K')
nodo_m = BinaryTreeNode('M')
nodo_n = BinaryTreeNode('N')

# --- Construcción del árbol ---
arbol = LinkedBinaryTreeExt()

arbol.add_root(nodo_a)
arbol.add_left_child(nodo_a, nodo_b)
arbol.add_right_child(nodo_a, nodo_f)

arbol.add_left_child(nodo_b, nodo_c)
arbol.add_right_child(nodo_b, nodo_d)

arbol.add_left_child(nodo_f, nodo_g)
arbol.add_right_child(nodo_f, nodo_k)

arbol.add_left_child(nodo_g, nodo_h)
arbol.add_right_child(nodo_g, nodo_i)

arbol.add_left_child(nodo_k, nodo_m)
arbol.add_right_child(nodo_k, nodo_n)

print("=== Árbol binario creado ===")
print(arbol)

# --- Pruebas de los métodos definidos en LinkedBinaryTreeExt ---
print("\n--- PRUEBAS DE MÉTODOS ---")
def safe_call(description, func):
    """Ejecuta una función mostrando su descripción y captura posibles errores."""
    try:
        result = func()
        print(f"{description}: {result}")
    except Exception as e:
        print(f"{description} -> Error: {e}")

try:
    print("Raíz:", arbol.root())
    #print("Altura del árbol:", arbol.())
    print("Tamaño total:", len(arbol))
    print("¿Está vacío?:", arbol.is_empty())
    safe_call("Recorrido INORDER", lambda: [n for n in arbol.inorder_traversal()])
    safe_call("Recorrido PREORDER", lambda: [n for n in arbol.preorder_traversal()])
    safe_call("Recorrido POSTORDER", lambda: [n for n in arbol.postorder_traversal()])

except Exception as e:
    print("Error al ejecutar los métodos:", e)
