# Listas completas

Tudo o que o SWADE tem, o cenário tem: adaptado, novo, ou ausente com motivo. A coluna **Core** é quanto o livro básico traz; a **Meta** é o mínimo de um cenário completo. Fonte rica passa muito da meta: aí o alvo é o inventário inteiro.

## Os três destinos de cada item
- **Do livro:** já serve como está. Não copie. Liste em uma entrada "O que usar do livro básico", com nome novo se o cenário tiver um.
- **Adaptado:** mesma regra, com nome, manifestação ou ajuste do cenário.
- **Novo:** a fonte tem algo que o livro não cobre.

Diga também o que do livro **não existe** naquele mundo (poderes proibidos, armas fora da época, Antecedentes Arcanos vetados).

## As listas

| Lista (`tipo/categoria`) | Core | Meta | O que não pode faltar |
|---|---|---|---|
| Raças e culturas (`ancestry`) | 10 | 4 | Só uma espécie? Faça culturas, castas ou origens com o mesmo orçamento |
| Complicações (`hindrance`) | 57 | 6 | As que só fazem sentido ali, Menores e Maiores |
| Vantagens de Antecedente | 24 | 4 | Origem, linhagem, treinamento |
| Antecedentes Arcanos | 5 | 1 | Cada fonte de poder do mundo: perícia, atributo, poderes iniciais, PP, lista permitida, Choque de Retorno próprio |
| Vantagens de Combate | 45 | 5 | Os estilos de luta marcantes |
| Vantagens de Liderança | 8 | 1 | |
| Vantagens de Poder | 14 | 3 | Uma por fonte de poder |
| Vantagens Profissionais | 12 | 5 | As profissões e classes da fonte |
| Vantagens Sociais | 14 | 2 | |
| Vantagens Estranhas | 8 | 2 | |
| Vantagens Lendárias | 9 | 2 | O auge de cada caminho |
| Poderes (`power`) | 54 | 12 | Nome do cenário, `fields.base`, manifestação e o que muda |
| Armas corpo a corpo | 30 | 8 | Uma icônica, e o básico de cada faixa |
| Armas à distância | 11 | 4 | |
| Armas de fogo ou energia | 40 | 6 | |
| Armas especiais | 43 | 4 | Área, pesadas, montadas |
| Armaduras (`armor`) | 35 | 5 | Leve, média, pesada e a icônica |
| Escudos | 8 | 2 | |
| Equipamento de aventura | 32 | 12 | Ferramentas de cada profissão |
| Vestuário, comida, munição | 21 | 2 de cada | Com a moeda do cenário |
| Eletrônicos, vigilância, acessórios, defesa | 17 | 2 de cada | Em mundo sem eletricidade, dispense |
| Animais e montarias | 4 | 2 | |
| Veículos de terra, ar e água | 47 | 4, 2, 2 | Naves entram no ar |
| Bestiário (`bestiary`) | 39 | 20 | Ver divisão abaixo |
| Regras de Ambientação | 17 | 3 | As oficiais escolhidas, e as novas |
| Mestre | 21 | 3 | Tom, encontros, ganchos |
| Criação de personagem | 7 | 1 | O passo a passo do cenário, com exemplo |

Perícias: use as 32 do livro. Perícia nova só para uma fonte de poder ou algo que o mundo inteiro faz. Prefira mudar o foco de uma existente.

Itens mágicos, relíquias e itens lendários não têm categoria própria: entram na categoria do objeto, com tag `item-especial`.

## Além das listas do livro
- **Arquétipos prontos:** 6 fichas de Novato, conferidas com `conferir_ficha.py`, uma por jeito marcante de jogar.
- **O mundo:** lugares, facções, linha do tempo curta, vocabulário. Só o que gera aventura.
- **Aventura de abertura:** gancho, três cenas (uma social ou de investigação, uma de perigo, um combate) e um rival Carta Selvagem.
- **Tabelas de Mestre:** encontros por região, complicações de missão, nomes.

## Bestiário: a divisão
- Cerca de metade são **Extras** de linha de frente, feitos para cair com um Ferimento.
- 20% são **Extras de elite**, com Resiliente ou uma habilidade que muda a cena.
- 20% são **Cartas Selvagens**: líderes, rivais com nome, monstros solitários.
- 10% são **grandes**, de Tamanho 4 ou mais, ou bandos.
- Cada facção ou região tem pelo menos um soldado, um especialista e um líder.
- Cada criatura tem **uma** coisa que o jogador vai lembrar. Três habilidades boas valem mais que dez.

## Dispensar uma lista
Escreva em `dispensas.json`: `{"weapon/firearm": "mundo sem pólvora; bestas ocupam o lugar"}`. "Não deu tempo" não é motivo. Rode `cobertura.py` com esse arquivo até dar FALTAS 0 e ERROS 0.
