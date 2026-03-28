# Análise da Calculadora - Grafo e Complexidade Ciclomática

## 1. Programação
O programa `calculadora.py` implementa uma calculadora simples que:
- Solicita dois números ao usuário
- Apresenta um menu com 4 operações (SOMA, SUBTRAÇÃO, MULTIPLICAÇÃO, DIVISÃO)
- Executa a operação escolhida
- Apresenta o resultado

## 2. Grafo de Fluxo de Controle

![Diagrama de fluxo de controle](diagramaPonderada.png)

## 3. Cálculo da Complexidade Ciclomática

A **Complexidade Ciclomática (CC)** mede o número de caminhos linearmente independentes através do código.

### Fórmula de McCabe:
**CC = E - N + 2P**

Onde:
- **E** = número de arestas (edges) no grafo
- **N** = número de nós (nodes) no grafo
- **P** = número de componentes conectados (geralmente 1)

### Contagem de Nós (N):
1. Início
2. Ler número1
3. Ler número2
4. Mostrar menu
5. Ler operação
6. Decisão: operacao == "1"?
7. Executar soma (calcula e exibe resultado)
8. Decisão: operacao == "2"?
9. Executar subtração (calcula e exibe resultado)
10. Decisão: operacao == "3"?
11. Executar multiplicação (calcula e exibe resultado)
12. Decisão: operacao == "4"?
13. Decisão: numero2 != 0?
14. Executar divisão (calcula e exibe resultado)
15. Mostrar erro divisão por zero
16. Mostrar operação inválida
17. Fim

**Total de Nós (N) = 17**

### Contagem de Arestas (E):
1. Início → Ler número1
2. Ler número1 → Ler número2
3. Ler número2 → Mostrar menu
4. Mostrar menu → Ler operação
5. Ler operação → operacao == "1"?
6. operacao == "1"? → (SIM) → Executar soma
7. Executar soma → Fim
8. operacao == "1"? → (NÃO) → operacao == "2"?
9. operacao == "2"? → (SIM) → Executar subtração
10. Executar subtração → Fim
11. operacao == "2"? → (NÃO) → operacao == "3"?
12. operacao == "3"? → (SIM) → Executar multiplicação
13. Executar multiplicação → Fim
14. operacao == "3"? → (NÃO) → operacao == "4"?
15. operacao == "4"? → (SIM) → numero2 != 0?
16. numero2 != 0? → (SIM) → Executar divisão
17. Executar divisão → Fim
18. numero2 != 0? → (NÃO) → Mostrar erro divisão por zero
19. Mostrar erro divisão por zero → Fim
20. operacao == "4"? → (NÃO) → Mostrar operação inválida
21. Mostrar operação inválida → Fim

**Total de Arestas (E) = 21**

### Cálculo:
**CC = E - N + 2P**
**CC = 21 - 17 + 2(1)**
**CC = 21 - 17 + 2**
**CC = 6**

---

## 4. Interpretação

**Complexidade Ciclomática = 6**

Isso significa que o programa possui **6 caminhos independentes** possíveis:

1. **Caminho 1**: SOMA (operacao == "1")
2. **Caminho 2**: SUBTRAÇÃO (operacao == "2")
3. **Caminho 3**: MULTIPLICAÇÃO (operacao == "3")
4. **Caminho 4**: DIVISÃO com sucesso (operacao == "4" E numero2 != 0)
5. **Caminho 5**: DIVISÃO por zero (operacao == "4" E numero2 == 0)
6. **Caminho 6**: Operação inválida (operacao != "1", "2", "3", "4")

### Classificação da Complexidade:
- **CC = 1-10**: Código simples, baixo risco
- **CC = 11-20**: Código moderadamente complexo
- **CC = 21-50**: Código complexo, alto risco
- **CC > 50**: Código muito complexo, não testável

**Conclusão**: Com CC = 6, o código está na faixa de **baixa complexidade**, sendo fácil de testar e manter.

---

## 5. Método Alternativo de Cálculo

Outra forma de calcular a Complexidade Ciclomática:

**CC = Número de pontos de decisão + 1**

Pontos de decisão no código:
1. `if operacao == "1"`
2. `elif operacao == "2"`
3. `elif operacao == "3"`
4. `elif operacao == "4"`
5. `if numero2 != 0` (dentro da divisão)

**CC = 5 + 1 = 6** ✓
