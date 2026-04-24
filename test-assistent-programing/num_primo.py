def eh_primo(n: int) -> bool:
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
    # Números menores ou iguais a 1 não são primos
    if n <= 1:
        return False

    # 2 e 3 são primos
    if n <= 3:
        return True

    # Elimina múltiplos de 2 e 3
    if n % 2 == 0 or n % 3 == 0:
        return False

    # Verifica divisores da forma 6k ± 1 até √n
    divisor_candidato = 5
    while divisor_candidato * divisor_candidato <= n:
        if n % divisor_candidato == 0 or n % (divisor_candidato + 2) == 0:
            return False
        divisor_candidato += 6

    return True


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


def main() -> None:
    """Função principal para executar o programa."""
    numero = solicitar_numero()
    if eh_primo(numero):
        print(f"{numero} é primo")
    else:
        print(f"{numero} não é primo")


if __name__ == "__main__":
    main()
