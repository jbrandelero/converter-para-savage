![converter-para-savage](docs/faixa.svg)

# converter-para-savage

Uma skill para o Claude que transforma **qualquer cenário** em uma ambientação completa de **Savage Worlds Edição Aventura (SWADE)**, em português: um RPG que você tem em PDF, o universo de uma série, um jogo, um filme ou uma ideia sua.

Ela lê o cenário, descobre o que faz dele único, combina com você o que muda e escreve tudo o que a mesa precisa, de raças a bestiário. O combate é medido em simulação, para continuar rápido e furioso.

> [!IMPORTANT]
> **O conteúdo gerado é só para uso particular.** Ele não pode ser distribuído, nem de graça, nem em parte. Quem usa um PDF ou documento na conversão precisa ser dono dele. [Leia as regras de uso](#regras-de-uso).

**Neste README:** [O que ela faz](#o-que-ela-faz) · [Instalação](#instalação) · [Como usar](#como-usar) · [Como funciona](#como-funciona) · [Duas opções](#duas-opções-para-cada-regra) · [Rápido e furioso](#rápido-e-furioso-medido) · [Scripts](#scripts) · [Regras de uso](#regras-de-uso) · [Dúvidas](#dúvidas-comuns)

## O que ela faz

- **Analisa antes de converter.** Lista todos os pontos marcantes do cenário, em ordem de peso: Essencial, Forte ou Cor.
- **Respeita o SWADE.** O cenário se encaixa no Savage Worlds. Regra nova é exceção, e só entra se você aprovar.
- **Dá duas opções quando a regra importa.** Uma sem alterar o SWADE, outra alterando, com o custo de cada uma na mesa.
- **Mostra um resumo do plano** antes de escrever o livro. É a única parada.
- **Gera todas as listas.** Tudo o que existe no SWADE existe no cenário, ou tem o motivo da ausência anotado.
- **Testa o combate.** Cada encontro é simulado e comparado com um do livro básico.
- **Entrega pronto para usar:** livro em JSON para o [SavageTools](https://github.com/jbrandelero/savagetools) e, se você quiser, um PDF diagramado.

### As listas

| Personagem | Equipamento | Mundo |
|---|---|---|
| Raças e culturas | Armas corpo a corpo, à distância, de fogo e especiais | Bestiário, com Extras, elites e Cartas Selvagens |
| Antecedentes e arquétipos prontos | Armaduras e escudos | Regras de Ambientação |
| Complicações | Equipamento de aventura e munição | Lugares, facções e ganchos |
| Vantagens de todos os tipos | Animais e montarias | Tabelas e encontros para o Mestre |
| Antecedentes Arcanos e poderes | Veículos de terra, ar e água | Aventura de abertura |

## Instalação

### No Claude (web, computador ou celular)

1. Baixe o arquivo [`converter-para-savage.skill`](converter-para-savage.skill). Ele é um ZIP com a pasta da skill.
2. No Claude, abra a sua lista de skills e escolha enviar uma skill. O caminho do menu muda de vez em quando: a [página de ajuda](https://support.claude.com/en/articles/12512180-use-skills-in-claude) tem o atual.
3. Se o envio só aceitar `.zip`, troque a extensão do arquivo.

A execução de código precisa estar ligada na sua conta, porque a skill roda scripts.

### No Claude Code

```bash
git clone https://github.com/jbrandelero/converter-para-savage
mkdir -p ~/.claude/skills
cp -r converter-para-savage/converter-para-savage ~/.claude/skills/
```

### O que você precisa ter

| Item | Para quê |
|---|---|
| **O livro básico do SWADE** em JSON (`swade-core.json`), feito do livro que você possui | Régua de números, vocabulário e validação. **Não acompanha a skill** |
| O PDF do cenário, se houver | Opcional. Sem ele, a skill usa informação pública |
| Python 3 | Já vem no ambiente do Claude |
| `pip install jsonschema` | Validar contra o esquema do app |
| `pip install typst numpy pillow` e `poppler-utils` | Só para gerar o PDF |

## Como usar

Peça com suas palavras:

```text
Quero jogar [seu universo favorito] em Savage Worlds. Não tenho livro, use a internet.
```
```text
Converta este RPG para SWADE. O PDF é meu e o resultado é só para a minha mesa.
```
```text
Crie 20 criaturas para o meu cenário e confira se o combate não ficou lento.
```
```text
Esta raça está equilibrada? Revise pelas regras de criação do SWADE.
```

Um universo inteiro passa por todas as fases. Um pedido pequeno, como uma raça ou uma arma, vai direto ao ponto.

## Como funciona

```mermaid
flowchart TD
    A[Uso e fontes] --> B[Análise do cenário]
    B --> C{O SWADE já cobre<br/>este ponto marcante?}
    C -- sim --> E[Resumo do plano]
    C -- não --> D[Opção A: sem alterar<br/>Opção B: alterando]
    D --> E
    E --> F([Você decide])
    F --> G[Gerar todas as listas]
    G --> H[Simular o combate]
    H -- lento --> G
    H -- passou --> I[Validar e revisar]
    I --> J[Livro em JSON e PDF]
```

### Peso dos pontos marcantes

| Peso | Quer dizer | No livro |
|---|---|---|
| **Essencial** | Sem ele, o cenário vira outro | Aparece em toda sessão, com regra própria ou presença forte nas listas |
| **Forte** | Um fã nota a falta na primeira sessão | Ao menos uma Vantagem, item ou criatura |
| **Cor** | Enriquece, mas o jogo anda sem ele | Nomes, manifestações e texto |

### Quem faz o quê

A skill se divide em papéis, cada um com o próprio arquivo de instruções em [`agents/`](converter-para-savage/agents):

| Papel | Entrega |
|---|---|
| Analista | Pontos marcantes, inventário e lacunas |
| Pesquisador | Dossiê com fontes, quando não há documento |
| Planejador | Opções A e B, resumo e plano |
| Conversor | O conteúdo reescrito em SWADE |
| Balanceador | Simulações e ajustes |
| Engenheiro de JSON | Livro que o app abre sem erro |
| Revisor | Leitura de quem vai mestrar hoje à noite |
| Ilustrador | Arte própria ou fornecida por você |
| Diagramador | PDF conferido página a página |
| Publicador | Entrega final, só para você |

## Duas opções para cada regra

Antes de propor regra nova, a skill tenta resolver com o que o SWADE já tem: manifestação, Vantagem existente, Regra de Ambientação oficial, ferramentas como Tarefa Dramática e Perseguição. Só o que sobra vira uma decisão sua, neste formato:

> **Calor do reator** (Essencial: a máquina que você força até o limite)
>
> **A. Sem alterar:** forçar a máquina é uma Ação Múltipla sem penalidade, que custa um nível de Fadiga ao veículo.
>
> **B. Alterando:** trilha de Calor de 0 a 4. Cada ação extra soma 1; em 4, role Vigor do piloto ou desligue.
>
> **Na mesa:** A é mais leve. B dá mais tensão e pede um marcador por máquina.

São no máximo quatro decisões por cenário, cada uma com uma recomendação. Toda regra nova cabe em um parágrafo e pode ser desligada sem refazer fichas.

## Rápido e furioso, medido

O `encontro.py` simula um combate de grupo com Benes, Absorção, Agrupar e Abalado, e compara com um encontro comum do SWADE. Este é um resultado real, com um grupo de rivais resistentes demais:

```text
                                            rodadas  p90  rolagens  vitoria  herois fora
(livro basico) Referencia: 4 Novatos x 8 Ex   9.0     16      115      71%        1.6
esponja                                      13.0     24      191      27%        3.0
   ! LENTO: 1.4x as rodadas da referencia; baixe Resistencia/Armadura ou suba dano
   ! ARRASTA: os piores casos duram 1.5x a referencia
   ! PESADO: 1.7x as rolagens da referencia; corte rolagem da regra nova ou reduza o numero de rivais
   ! TRAVA: 3% nao acabam em 30 rodadas
```

O que reprova é simplificado ou cortado, mesmo que seja fiel à fonte. A simulação joga sem tática e por isso dura mais que uma mesa de verdade: o que importa é a proporção.

## Scripts

Ficam em [`scripts/`](converter-para-savage/scripts) e funcionam sozinhos, sem o Claude. A explicação de uso está no topo de cada arquivo.

| Script | Para quê |
|---|---|
| `encontro.py` | Compara o ritmo de um combate com o do livro básico |
| `simular.py` | Chance de ferir e duelos |
| `cobertura.py` | Confere se todas as listas existem e estão jogáveis |
| `numeros.py` | Tira tabelas de comparação do seu livro básico |
| `matriz.py` | Garante que todo item da fonte teve um destino |
| `validar_livros.py` | Esquema, vocabulário, referências e dependências |
| `conferir_texto.py` | Texto fora do padrão e sobras de inglês |
| `conferir_ficha.py` | Contas de criação e Progressos |
| `texto_ausente.py` | Descrição que sumiu do PDF |

Para experimentar o simulador:

```bash
cd converter-para-savage
python3 scripts/encontro.py --exemplo > encontro.json
python3 scripts/encontro.py encontro.json
```

<details>
<summary><b>Estrutura do repositório</b></summary>

```text
converter-para-savage.skill      pacote pronto para instalar
converter-para-savage/
├── SKILL.md                     fases, regras e quem chamar em cada hora
├── agents/                      instruções de cada papel
├── references/                  uso e fontes, opções de regra, listas, ritmo, estilo
├── scripts/                     simulação, cobertura e validação
└── assets/                      esquema do app, vocabulário e gerador de PDF
```

Mudou algo na pasta? Refaça o pacote na raiz do repositório:

```bash
rm converter-para-savage.skill
zip -r converter-para-savage.skill converter-para-savage -x '*__pycache__*'
```

</details>

## Regras de uso

1. **Uso particular.** O que a skill gera serve para você preparar e jogar na sua mesa.
2. **Sem distribuição.** Não venda, não publique e não repasse os arquivos gerados: nada de repositório público, link aberto, grupo ou servidor de Discord.
3. **Seja dono do documento.** Só use PDF ou livro que você comprou, recebeu do autor ou da editora, ou escreveu.
4. **Sem documento, só fonte pública.** Wikis, sites oficiais, SRD e artigos valem. Cópia escaneada e conteúdo pago de terceiros, não.
5. **O aviso fica.** Todo livro gerado leva a frase "Uso particular. Não distribuir."

Estas regras tratam do **conteúdo gerado**. Este repositório traz só a ferramenta: não há aqui texto, tabela ou arte de livro algum.

## Dúvidas comuns

**Preciso saber regras de SWADE?**
Ajuda, mas a skill explica as decisões em termos do que muda na mesa.

**Posso usar sem o `swade-core.json`?**
Dá para analisar, planejar e simular. Para comparar números e validar o livro, você precisa do seu.

**Funciona com outro app que não o SavageTools?**
O JSON segue o formato dele. Você também pode pedir o resultado em texto, fichas ou PDF.

**Quanto demora?**
Depende do tamanho. Uma raça sai em uma resposta; um universo grande pode levar várias sessões, e a skill guarda o estado do trabalho.

**Posso passar o livro para os meus jogadores?**
Jogue com ele na mesa à vontade. Entregar os arquivos já é distribuir.

## Contribuidores

- [jbrandelero](https://github.com/jbrandelero): criação e direção do projeto

## Avisos

Projeto não oficial, feito por fã, sem ligação com a Pinnacle Entertainment Group, com editoras licenciadas ou com a Anthropic. Savage Worlds e as marcas relacionadas pertencem aos seus donos, assim como os cenários que você converter.

As fontes Barlow e Saira, usadas no PDF, seguem a [SIL Open Font License 1.1](converter-para-savage/assets/pdf/fonts/LICENCA.txt).
