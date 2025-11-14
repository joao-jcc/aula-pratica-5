# Programa de Ordenação de Vetores

Este projeto implementa algoritmos simples de ordenação em Python e demonstra o uso do GitHub Actions para teste em múltiplos sistemas operacionais e versões de Python.

## Algoritmos Implementados

- **Bubble Sort**: Algoritmo simples que compara elementos adjacentes
- **Selection Sort**: Encontra o menor elemento e o coloca na posição correta
- **Insertion Sort**: Insere cada elemento na posição correta de um subarray ordenado

## Estrutura do Projeto

```
aula-pratica-5/
├── ordenacao.py          # Implementação dos algoritmos de ordenação
├── test_ordenacao.py     # Testes unitários
├── requirements.txt      # Dependências do projeto
├── .github/
│   └── workflows/
│       └── tests.yml     # Configuração do GitHub Actions
└── README.md            # Este arquivo
```

## Testes

O projeto inclui 8 testes unitários que cobrem diferentes cenários:

1. Vetor com números desordenados
2. Vetor já ordenado
3. Vetor em ordem decrescente
4. Vetor com elementos repetidos
5. Vetor com um único elemento
6. Vetor vazio
7. Vetor com dois elementos
8. Vetor com números negativos

## GitHub Actions

O projeto está configurado para executar testes automaticamente em:

### Sistemas Operacionais
- Ubuntu (Linux)
- macOS
- Windows

### Versões do Python
- Python 3.10
- Python 3.11
- Python 3.12

## Como Executar Localmente

### Pré-requisitos
- Python 3.10 ou superior
- pip

### Instalação
```bash
# Clone o repositório
git clone https://github.com/joao-jcc/aula-pratica-5.git
cd aula-pratica-5

# Instale as dependências
pip install -r requirements.txt
```

### Executar o programa
```bash
python ordenacao.py
```

### Executar os testes
```bash
# Com pytest
python -m pytest test_ordenacao.py -v

# Com unittest
python -m unittest test_ordenacao.py -v
```

## CI/CD com GitHub Actions

Toda vez que há um push ou pull request para as branches `main` ou `develop`, o GitHub Actions executa automaticamente:

1. Setup do ambiente Python para cada combinação de SO e versão
2. Instalação das dependências
3. Execução dos testes com pytest
4. Execução com unittest como fallback em caso de falha

Isso garante que o código funciona corretamente em diferentes ambientes antes de ser integrado.

## Contribuição

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## Licença

Este projeto é licenciado sob a MIT License.