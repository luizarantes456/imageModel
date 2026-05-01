# Projeto ImageModel

Este projeto reúne exemplos de código em Python e materiais explicativos voltados para boas práticas de programação, refatoração e depuração. Ele também inclui uma página HTML estática que parece servir como material de apresentação.

## Estrutura do repositório

- `index.html` - Página estática em HTML/CSS com layout de apresentação.
- `test-assistent-programing/` - Pasta com scripts Python e explicações associadas.
  - `num_primo.py` - Verificador interativo de números primos com validação de entrada.
  - `refatoracao.py` - Cálculo de estatísticas de uma lista de números e formatação de resultado.
  - `explicacao_debug.md` - Análise de erros em código e correções sugeridas.
  - `explicacao_numprimo.md` - Explicação técnica detalhada do algoritmo de verificação de primos.
  - `explicacao_refatoracao.md` - Explicação técnica detalhada do script de refatoração e estatísticas.

## Objetivos

- Demonstrar conceitos de programação em Python.
- Expor boas práticas de clean code como:
  - tipagem estática com type hints
  - docstrings em estilo Google
  - nomes de variáveis descritivos
  - modularização por função
  - tratamento de entrada e validação
- Fornecer documentação explicativa para ajudar no aprendizado.

## Como usar

### Executar o verificador de números primos

No terminal, a partir da raiz do projeto:

```powershell
python .\test-assistent-programing\num_primo.py
```

O script solicita um número inteiro e informa se ele é primo ou não.

### Executar o script de estatísticas

```powershell
python .\test-assistent-programing\refatoracao.py
```

O script calcula soma, média, maior e menor valores para uma lista de exemplo e exibe o resultado formatado.

### Abrir a página HTML

Basta abrir `index.html` em um navegador para visualizar a página.

## Dependências

Este projeto usa apenas a biblioteca padrão do Python e não necessita de dependências externas.

## Notas adicionais

- Os arquivos `.md` na pasta `test-assistent-programing` contêm explicações detalhadas sobre lógica, decisões de projeto e correções de erro.
- O código Python está escrito para ser simples e didático, ideal para estudo e revisão.
