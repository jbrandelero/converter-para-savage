# Régua de números

Os números de comparação saem do livro básico **da pessoa**. No começo do projeto, gere as tabelas:

```
python3 scripts/numeros.py swade-core.json -o numeros-do-core.md
```

Saem armas, proteções, veículos, valor dos traços raciais, Antecedentes Arcanos, poderes e bestiário. O arquivo fica na pasta do projeto dela. Não o coloque na skill nem em repositório público.

Sem o `swade-core.json`, peça-o ou peça o livro que ela possui. Não preencha tabela de memória.

## Como encaixar um item novo
1. Ache no livro o equivalente mais próximo e parta dos números dele.
2. **Um ponto a mais em algo pede um a menos em outra coisa:** dano, PA, alcance, CdT, Força Mínima, custo.
3. Arma icônica pode ficar meio degrau acima, se for rara.
4. Sair da faixa da categoria exige motivo escrito.
5. Moeda própria: converta tudo pela mesma razão, a partir do dinheiro inicial do livro, e escreva a conta.

## Chance de um acerto simples causar 1 Ferimento ou mais

| Dano | Res 5 | Res 7 | Res 9 | Res 11 | Res 13 |
|---|---|---|---|---|---|
| d6+d4 | 30% | 21% | 12% | 7% | 4% |
| 2d6 | 38% | 25% | 17% | 10% | 6% |
| 2d8 | 56% | 38% | 26% | 17% | 12% |
| 3d6 | 76% | 57% | 42% | 30% | 21% |
| 2d10 | 72% | 55% | 40% | 28% | 19% |
| 3d8 | 89% | 77% | 63% | 48% | 36% |

Calculada por simulação, com o alvo ainda não Abalado. Desconte antes a PA da Armadura do alvo; para outros valores, `simular.py dano`. **Cada +2 de Resistência corta de um terço a metade dos Ferimentos**, e por isso armadura distribuída sem cuidado mata o ritmo.

## Raças
A soma dos traços é +2, com o valor de cada um na tabela gerada. Mundo de heróis maiores que o normal pode usar outra soma para todos, dita nas regras (`cobertura.py --soma-raca`).

## Antecedente Arcano novo
Parta do mais parecido. Mude perícia, lista de poderes e Choque de Retorno, e não o total de Pontos de Poder.
