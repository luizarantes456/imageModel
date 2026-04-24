# Explicação Técnica - Verificador de Números Primos (Versão Otimizada)

## Melhorias com Clean Code

Este código refatorado aplica as seguintes técnicas de clean code:

✅ **Type Hints** - Melhor legibilidade e detecção de erros  
✅ **Docstrings Descritivas** - Documentação completa e profissional  
✅ **Variáveis Nomeadas** - `divisor_candidato` em vez de `i`  
✅ **Comentários Estratégicos** - Explicam o "por quê", não o "como"  
✅ **Separação de Responsabilidades** - Funções com propósito único  
✅ **Padrão main()** - Estrutura profissional de programa Python  

---

## Análise Detalhada

### Função Principal - `eh_primo()` (Linhas 1-37)

```python
def eh_primo(n: int) -> bool:
```
- `n: int` - Type hint indicando que aceita um inteiro
- `-> bool` - Type hint indicando que retorna um booleano
- Melhora legibilidade e permite IDEs detectar uso incorreto

**Docstring Profissional (Linhas 2-14):**
```python
    """
    Verifica se um número é primo.
    
    Implementa o algoritmo de verificação otimizado usando a propriedade
    de que todos os primos maiores que 3 têm a forma 6k ± 1.
    
    Args:
        n: Número inteiro a ser verificado.
    
    Returns:
        True se n é primo, False caso contrário.
    
    Complexity:
        Time: O(√n)
        Space: O(1)
    """
```
- **Args:** Documenta os parâmetros
- **Returns:** Descreve o que a função retorna
- **Complexity:** Valioso para análise de performance

---

### Verificação 1 - Números ≤ 1 (Linhas 16-17)
```python
    # Números menores ou iguais a 1 não são primos
    if n <= 1:
        return False
```
- Comentário explica o **por quê** da verificação
- Qualquer número ≤ 1 não é primo por definição matemática

---

### Verificação 2 - Números 2 e 3 (Linhas 19-21)
```python
    # 2 e 3 são primos
    if n <= 3:
        return True
```
- Otimização: Retorna imediatamente para primos pequenos
- Evita processamento desnecessário

---

### Verificação 3 - Divisibilidade por 2 e 3 (Linhas 23-25)
```python
    # Elimina múltiplos de 2 e 3
    if n % 2 == 0 or n % 3 == 0:
        return False
```
- Remove ~66% dos candidatos não-primos com apenas 2 operações
- `n % 2 == 0`: testa se é par
- `n % 3 == 0`: testa se é divisível por 3

---

### Loop Principal com Variável Descritiva (Linhas 27-33)
```python
    # Verifica divisores da forma 6k ± 1 até √n
    divisor_candidato = 5
    while divisor_candidato * divisor_candidato <= n:
        if n % divisor_candidato == 0 or n % (divisor_candidato + 2) == 0:
            return False
        divisor_candidato += 6
```

**Melhorias:**
- `divisor_candidato` - Nome autoexplicativo substituindo `i`
- Comentário descreve o padrão 6k ± 1
- Mais legível e manutenível

**Lógica:**
- Testa divisores até √n (propriedade fundamental)
- Testa dois divisores por iteração: `divisor_candidato` e `divisor_candidato + 2`
- Incrementa por 6 (próximo par 6k ± 1)

---

### Retorno Final (Linha 35)
```python
    return True
```
Se nenhum divisor foi encontrado, o número é primo.

---

## Função Auxiliar - `solicitar_numero()` (Linhas 39-51)

```python
def solicitar_numero() -> int:
    """Solicita um número inteiro ao usuário e valida a entrada."""
    while True:
        entrada = input("Digite um número inteiro: ").strip()
        if not entrada:
            print("Por favor, informe um número.")
            continue

        try:
            return int(entrada)
        except ValueError:
            print("Entrada inválida. Informe um número inteiro válido.")
```

**Melhorias:**
- Solicita explicitamente que o usuário informe um valor
- Valida a entrada e trata casos inválidos
- Evita que o programa quebre ao receber texto não numérico
- Mantém a estrutura clara com tipo de retorno `int`

---

## Função Main (Linhas 53-61)

```python
def main() -> None:
    """Função principal para executar o programa."""
    numero = solicitar_numero()
    if eh_primo(numero):
        print(f"{numero} é primo")
    else:
        print(f"{numero} não é primo")
```

**Padrão Profissional:**
- `main()` dirige a execução do programa
- Interage com o usuário uma única vez e delega validação a outra função
- Segue o padrão Python recomendado para execução direta

---

## Bloco de Execução (Linhas 64-65)

```python
if __name__ == "__main__":
    main()
```

**Benefícios:**
- Código só executado quando arquivo é rodado diretamente
- Permite import do arquivo em outros projetos sem efeitos colaterais
- Padrão Python de ouro

---

## Comparação: Antes vs Depois

| Aspecto | Antes | Depois |
|--------|-------|--------|
| **Type Hints** | Não | ✅ Sim |
| **Documentação** | Simples | ✅ Profissional (Args, Returns, Complexity) |
| **Nomes de Variáveis** | `i` (vago) | `divisor_candidato` (claro) |
| **Comentários** | Poucas | ✅ Estratégicos e explicativos |
| **Modularização** | Monolítica | ✅ 3 funções com responsabilidades claras |
| **Função main() | Não | ✅ Sim |
| **Output** | True/False | ✅ Mensagens descritivas |
| **Manutenibilidade** | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |

---

## Análise de Complexidade

### Complexidade de Tempo: O(√n)
- Verifica divisores apenas até a raiz quadrada de n
- Muito eficiente para números grandes

### Complexidade de Espaço: O(1)
- Usa apenas variáveis escalares
- Não aloca estruturas de dados proporcionais ao tamanho de n

### Otimizações Utilizadas
1. **Eliminação de pares:** Descarta todos os pares após verificar 2
2. **Teste de divisibilidade por 3:** Reduz candidatos restantes
3. **Padrão 6k ± 1:** Exploita propriedade matemática dos primos
4. **Verificação até √n:** Reduz operações drasticamente

---

## Exemplos de Execução

```
1 não é primo
2 é primo
3 é primo
4 não é primo
16 não é primo
17 é primo
19 é primo
20 não é primo
23 é primo
```

---

## Princípios de Clean Code Aplicados

### 1. **Nomes Significativos**
- Variáveis e funções descrevem claramente seu propósito
- `divisor_candidato` vs `i`

### 2. **Funções com Uma Responsabilidade**
- `eh_primo()`: verifica se é primo
- `exibir_resultado_primo()`: exibe resultados
- `main()`: orquestra execução

### 3. **Documentação Clara**
- Docstrings com propósito, argumentos, retornos e complexidade

### 4. **Type Hints**
- Facilita entendimento sem ler documentação
- Permite detecção de erros pela IDE

### 5. **Comentários Justificados**
- Explicam "por quê buscamos exclusivamente de 5 em 5"
- Não repetem o que o código já diz


