class Nodo:
    """Clase que representa un nodo del árbol binario."""

    def __init__(self, valor):
        """
        Inicializa un nodo con un valor.

        :param valor: Valor que se almacenará en el nodo
        """
        self.valor = valor
        self.izq = None  # Referencia al hijo izquierdo
        self.der = None  # Referencia al hijo derecho


class ArbolBinario:
    """Clase que representa un árbol binario de búsqueda."""

    def __init__(self):
        """Inicializa el árbol con la raíz vacía."""
        self.raiz = None

    def insertar_nodo(self, valor):
        """
        Inserta un nodo en el árbol.

        :param valor: Valor a insertar
        """
        if self.raiz is None:
            # Si el árbol está vacío, el nuevo nodo es la raíz
            self.raiz = Nodo(valor)
        else:
            # Si no está vacío, se inserta recursivamente
            self._insertar(self.raiz, valor)

    def _insertar(self, nodo, valor):
        """
        Método auxiliar recursivo para insertar un nodo.

        :param nodo: Nodo actual
        :param valor: Valor a insertar
        """
        if valor < nodo.valor:
            # Insertar en el subárbol izquierdo
            if nodo.izq is None:
                nodo.izq = Nodo(valor)
            else:
                self._insertar(nodo.izq, valor)
        else:
            # Insertar en el subárbol derecho
            if nodo.der is None:
                nodo.der = Nodo(valor)
            else:
                self._insertar(nodo.der, valor)

    def es_vacio(self):
        """
        Verifica si el árbol está vacío.

        :return: True si está vacío, False en caso contrario
        """
        return self.raiz is None

    def es_hoja(self, nodo):
        """
        Verifica si un nodo es hoja (no tiene hijos).

        :param nodo: Nodo a verificar
        :return: True si es hoja, False en caso contrario
        """
        return nodo is not None and nodo.izq is None and nodo.der is None

    def buscar(self, valor):
        """
        Busca un valor en el árbol.

        :param valor: Valor a buscar
        :return: True si existe, False si no
        """
        return self._buscar(self.raiz, valor)

    def _buscar(self, nodo, valor):
        """
        Método auxiliar recursivo para buscar un valor.

        :param nodo: Nodo actual
        :param valor: Valor a buscar
        :return: True o False
        """
        if nodo is None:
            return False

        if nodo.valor == valor:
            return True

        if valor < nodo.valor:
            return self._buscar(nodo.izq, valor)

        return self._buscar(nodo.der, valor)

    def in_orden(self):
        """
        Recorre el árbol en inorden (izquierda, raíz, derecha).
        """
        self._in_orden(self.raiz)
        print()

    def _in_orden(self, nodo):
        """
        Método auxiliar recursivo para recorrido inorden.

        :param nodo: Nodo actual
        """
        if nodo is not None:
            self._in_orden(nodo.izq)
            print(nodo.valor, end=" ")
            self._in_orden(nodo.der)

    def pre_orden(self):
        """
        Recorre el árbol en preorden (raíz, izquierda, derecha).
        """
        self._pre_orden(self.raiz)
        print()

    def _pre_orden(self, nodo):
        """
        Método auxiliar recursivo para recorrido preorden.

        :param nodo: Nodo actual
        """
        if nodo is not None:
            print(nodo.valor, end=" ")
            self._pre_orden(nodo.izq)
            self._pre_orden(nodo.der)

    def post_orden(self):
        """
        Recorre el árbol en postorden (izquierda, derecha, raíz).
        """
        self._post_orden(self.raiz)
        print()

    def _post_orden(self, nodo):
        """
        Método auxiliar recursivo para recorrido postorden.

        :param nodo: Nodo actual
        """
        if nodo is not None:
            self._post_orden(nodo.izq)
            self._post_orden(nodo.der)
            print(nodo.valor, end=" ")


arbol = ArbolBinario()

arbol.insertar_nodo(10)
arbol.insertar_nodo(5)
arbol.insertar_nodo(15)
arbol.insertar_nodo(3)
arbol.insertar_nodo(7)
print("¿Está vacío?", arbol.es_vacio())
print("Buscar 7:", arbol.buscar(7))
print("Buscar 20:", arbol.buscar(20))

print("InOrden:")
arbol.in_orden()
print("PreOrden:")
arbol.pre_orden()

print("PostOrden:")
arbol.post_orden()           