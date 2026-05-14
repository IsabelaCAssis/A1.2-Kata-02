# Análise dos problemas

#1.
#Análise de Custo (Problema 1):Tempo: $O(n)$, onde $n$ é o número de nós, pois visitamos cada nó uma vez.
# Memória Auxiliar: $O(n)$,
#  devido à pilha de recursão. Cada nó adiciona um frame na stack.
# Caso de 10.000 nós: Ocorrerá um erro de RecursionError (estouro de pilha), pois o limite padrão de recursão do Python costuma ser 1.000.

#2.
#Tempo: $O(n)$.
# No pior caso, o ponteiro rápido percorre a lista/ciclo linearmente em relação ao número de nós.Memória Auxiliar:
# $O(1)$. Usamos apenas dois ponteiros, independente do tamanho da lista.Comparação com Set:
# Usar um set para guardar endereços de memória custaria $O(n)$ de memória.
# O algoritmo de Floyd (Hare and Tortoise) é melhor porque resolve o problema com memória constante, sendo ideal para sistemas com recursos limitados.

#3.
# Pior Caso (Tempo): $O(n)$, quando a lista está perfeitamente ordenada e precisamos chegar ao fim.
# Melhor Caso (Tempo): $O(1)$, se a violação ocorrer logo entre o primeiro e o segundo nó.
# Memória Auxiliar: $O(n)$, devido à pilha de chamadas recursivas para percorrer a lista.

#-------------------//-----------------------//----------------------//------------------------//----------------------//----------------------//-----------------
#Isabela Corrêa de Assis - 2026.1 - A1.2 - Kata 02