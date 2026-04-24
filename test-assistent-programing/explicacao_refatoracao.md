Explicação linha por linha
from typing import Iterable, Tuple

Importa os tipos Iterable e Tuple do módulo typing para anotar tipos das funções.
def calculate_list_statistics(numbers: Iterable[float]) -> Tuple[float, float, float, float]:

Define a função calculate_list_statistics que recebe um iterável de números (numbers) e retorna uma tupla com quatro valores float.
4-13. Docstring da função

Explica o que a função faz, quais são os argumentos esperados, o que ela retorna e que exceção pode ser lançada.
values = list(numbers)
Converte o iterável numbers para uma lista chamada values. Isso permite usar len, sum, max e min.
15-16.

if not values:
Verifica se a lista está vazia.
raise ValueError("numbers must contain at least one value")
Se estiver vazia, lança um erro informando que precisa haver ao menos um valor.
total = sum(values)
Calcula a soma de todos os valores da lista.
mean = total / len(values)
Calcula a média dividindo a soma pelo número de elementos.
maximum = max(values)
Encontra o maior valor da lista.
minimum = min(values)
Encontra o menor valor da lista.
return total, mean, maximum, minimum
Retorna uma tupla com total, média, maior e menor valores.
def format_statistics(total: float, mean: float, maximum: float, minimum: float) -> str:
Define a função format_statistics que recebe quatro números e retorna uma string formatada.
26-30.

Retorna uma string com várias linhas:
total: ...
media: ...
maior: ...
menor: ...
Observe que a palavra media está em português, enquanto a função usa nomes em inglês.
if __name__ == "__main__":
Verifica se o arquivo está sendo executado diretamente (não importado como módulo).
numbers = [23, 7, 45, 2, 67, 12, 89, 34, 56, 11]
Define a lista de números usada como entrada.
total, mean, max_value, min_value = calculate_list_statistics(numbers)
Chama calculate_list_statistics com a lista e atribui os quatro resultados às variáveis.
print(format_statistics(total, mean, max_value, min_value))
Chama format_statistics para criar a string de saída e imprime o resultado no console.
Resumo
calculate_list_statistics calcula soma, média, maior e menor valores de uma sequência numérica.
format_statistics monta uma saída de texto com esses valores.
O bloco if __name__ == "__main__": executa o exemplo quando o script é rodado diretamente.