class Node:
    def __init__(self, valor, proximo=None):
        self.valor = valor
        self.proximo = proximo

def reverse(head):
    if head is None or head.proximo is None:
        return head
    
    novo_head = reverse(head.proximo)
    
    head.proximo.proximo = head
    head.proximo = None
    
    return novo_head

# --- Testes Problema 1 ---
def to_list(head):
    resultado = []
    atual = head
    while atual is not None:
        resultado.append(atual.valor)
        atual = atual.proximo
    return resultado

# 1. Lista vazia
assert reverse(None) is None
# 2. Lista com 1 elemento
assert to_list(reverse(Node(1))) == [1]
# 3. Lista com 2 elementos
assert to_list(reverse(Node(1, Node(2)))) == [2, 1]
# 4. Lista com 3+ elementos e verificação de ciclo
h3 = Node(1, Node(2, Node(3)))
novo = reverse(h3)
assert to_list(novo) == [3, 2, 1]
assert h3.proximo is None # h3 agora é o último nó