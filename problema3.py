class Node:
    def __init__(self, valor, proximo=None):
        self.valor = valor
        self.proximo = proximo
def check_invariant(head):
    if head is None or head.proximo is None:
        return True
    
    if head.valor > head.proximo.valor:
        return False
    
    return check_invariant(head.proximo)

# --- Testes Problema 3 ---
# 1. Lista vazia
assert check_invariant(None) is True
# 2. Lista com 1 elemento
assert check_invariant(Node(10)) is True
# 3. Caso feliz (ordenada)
assert check_invariant(Node(1, Node(2, Node(3)))) is True
# 4. Violação na primeira comparação
assert check_invariant(Node(10, Node(5, Node(20)))) is False
# 5. Violação no meio
assert check_invariant(Node(1, Node(2, Node(1, Node(4))))) is False