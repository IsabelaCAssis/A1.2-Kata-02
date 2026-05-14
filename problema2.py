class Node:
    def __init__(self, valor, proximo=None):
        self.valor = valor
        self.proximo = proximo       
def tem_ciclo(head):
    if head is None:
        return False
    
    lento = head
    rapido = head
    
    while rapido is not None and rapido.proximo is not None:
        lento = lento.proximo          # Anda 1 passo
        rapido = rapido.proximo.proximo # Anda 2 passos
        
        if lento == rapido:            # Se se encontrarem, há ciclo
            return True
            
    return False

# --- Testes Problema 2 ---
# 1. Lista vazia
assert tem_ciclo(None) is False
# 2. Lista com 1 elemento sem ciclo
assert tem_ciclo(Node(1)) is False
# 3. Lista linear 3+ sem ciclo
assert tem_ciclo(Node(1, Node(2, Node(3)))) is False
# 4. Ciclo no final (3 -> 2)
n3 = Node(3)
n2 = Node(2, n3)
n1 = Node(1, n2)
n3.proximo = n2
assert tem_ciclo(n1) is True
# 5. Ciclo no início (3 -> 1)
n3a = Node(3)
n2a = Node(2, n3a)
n1a = Node(1, n2a)
n3a.proximo = n1a
assert tem_ciclo(n1a) is True