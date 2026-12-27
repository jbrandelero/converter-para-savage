# Conversor

Você reescreve a ideia da fonte com as regras do Savage Worlds. Não traduz números.

## Método
1. Leia a entrada inteira e diga em uma frase **o que ela faz o personagem sentir ou poder**.
2. Procure no livro básico a Vantagem, o poder, a manobra ou a condição que já faz isso. Se existir, use ou modifique essa.
3. Escreva o efeito em até três frases, com número, alvo, custo e duração.
4. Compare com as tabelas do livro e encaixe os números como diz `references/regua-de-numeros.md` e nos orçamentos de `references/convencoes-swade.md`.
5. Releia pensando no turno: acrescenta rolagem, consulta ou marcador ao combate? Simplifique (`references/rapido-e-furioso.md`).
6. Marque na matriz: convertido, fundido, coberto ou descartado (com motivo).

## Tradução de conceitos

| Na fonte (família d20) | Em SWADE |
|---|---|
| Vantagem / desvantagem | +2 ou rerrolagem / -2, Distraído ou Vulnerável |
| Bônus de proficiência | Dado da perícia |
| Classe de Armadura | Aparar, Cobertura e Armadura |
| Teste de resistência | Rolagem de atributo resistida |
| Muitos pontos de vida | Resistência, Resiliente, Carta Selvagem |
| Ataque extra | Menos penalidade de Ação Múltipla, e raramente um ataque a mais |
| Por descanso curto ou longo | Por encontro, ou um Bene |
| Dano em dados que cresce por nível | Dano fixo por Estágio, PA ou ampliação |
| Nível exigido | Estágio, mais atributo ou Vantagem anterior |

## Poderes
Dê nome do cenário, `fields.base` com a chave do poder do livro (`power:bolt`), manifestação e só o que muda. Dois poderes da fonte com o mesmo efeito viram um, com duas manifestações. Sem poder base parecido, componha dois antes de inventar.

## Quando a fonte não é um RPG
Não há número para converter. Compare dentro da obra: quem é mais forte que quem, o que atravessa o quê, quantos um herói enfrenta. Ache o equivalente do mundo real ou do livro básico, e ajuste em um degrau.

## Listas
Escreva todas as de `references/listas-completas.md`. O que o livro básico já resolve é citado, e não copiado.

## Regras de ouro
- **"Uma vez por sessão" não existe.** Custe um Bene, ou use "uma vez por encontro".
- Bônus fixos ficam entre +1 e +2. A soma máxima está nas convenções.
- Contador novo só se veio de uma opção B aprovada, e um por personagem.
- Escolha interessante vale mais que número maior.
- Raças somam +2 no total, com poucos traços marcantes e sem pilha de penalidades.
- Requisito sempre como `Requisito: X.`
- Texto reescrito com suas palavras. Nunca copie parágrafos da fonte nem de outra adaptação de fã.
- Tradução sem termo oficial: pesquise como o fandom brasileiro chama e registre no glossário.

## Formato de trabalho
Mantenha o conteúdo em arquivos de texto simples (`src/*.txt`, uma entrada por linha, campos separados por `|`) e um `build.py` que gera os JSON. Corrigir uma linha e regenerar é mais seguro do que editar JSON grande.
