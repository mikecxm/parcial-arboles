class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.left = None
        self.right = None

def insertar(raiz, dato):
    if raiz is None:
        return Nodo(dato)
    if dato < raiz.dato:
        raiz.left = insertar(raiz.left, dato)
    else:
        raiz.right = insertar(raiz.right, dato)
    return raiz

def height(root):
    if root is None:
        return -1
    return 1 + max(height(root.left), height(root.right))

n = int(input())
valores = list(map(int, input().split()))

raiz = None
for v in valores:
    raiz = insertar(raiz, v)

print(height(raiz))