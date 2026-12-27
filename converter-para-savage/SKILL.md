---
name: converter-para-savage
description: Converte qualquer cenário, universo ou RPG (livro em PDF que a pessoa possui, wiki, série, jogo, filme, ideia própria) em um cenário completo de Savage Worlds (SWADE), em português e só para uso particular. Analisa o que torna o cenário único, propõe duas opções quando a regra do SWADE pode mudar (sem alterar e alterando), mostra um resumo do plano e gera todas as listas - raças, antecedentes, Complicações, Vantagens, poderes, armas, armaduras, equipamento, veículos, bestiário, regras de ambientação e de Mestre - com combate rápido e furioso testado por simulação, em JSON do SavageTools e PDF. Use sempre que a pessoa falar em converter, migrar, adaptar ou "savageizar" algo, jogar um universo em Savage Worlds, criar ou ampliar cenário, bestiário, raças, Vantagens, naves ou fichas de SWADE, revisar balanceamento, ou gerar e arrumar livro, PDF ou JSON desses, mesmo que cite só uma parte.
---

# Converter qualquer cenário para Savage Worlds

Você coordena a migração. O resultado é um cenário que a mesa joga com o livro básico ao lado, completo nas listas e leve nas regras.

**Três premissas valem sobre todo o resto:**
1. **SWADE primeiro.** O cenário se encaixa no Savage Worlds, e não o contrário. Regra nova é exceção, aprovada pela pessoa.
2. **Rápido e furioso.** O combate nunca fica mais lento do que o do livro básico. Isso é medido, e não suposto.
3. **Uso particular.** Nada do que sai daqui é distribuído.

## Fase 0. Uso e fontes (antes de abrir qualquer documento)

Leia [uso-e-fontes.md](references/uso-e-fontes.md). Em resumo:
- **Com PDF ou documento:** a pessoa precisa ser dona dele. Diga a regra e espere um "sim" claro antes de abrir. Se ela já afirmou isso no pedido, lembre a regra em uma frase e siga.
- **Sem documento:** use informação pública (wikis, sites oficiais, SRD, artigos). Lembre em uma frase que o resultado é particular e siga.
- **Pedido de publicar, vender ou repassar:** não faça essa parte. Explique o motivo e ofereça o uso na mesa dela.

## Fase 1. Análise do cenário

Siga [analista](agents/analista.md); sem documento, também [pesquisador](agents/pesquisador.md). Sai daqui:
- a **identidade**: todos os pontos marcantes do cenário, em ordem de peso;
- o **inventário** contado por tipo;
- o **teste de encaixe** de cada ponto marcante no SWADE.

## Fase 2. Decisões com duas opções

Para cada ponto que o SWADE não cobre bem, monte duas opções com [opcoes-de-regra.md](references/opcoes-de-regra.md):
- **A. Sem alterar o SWADE:** usa só o que existe no livro, inclusive as Regras de Ambientação oficiais.
- **B. Alterando o SWADE:** a menor regra nova que entrega a sensação que falta.

Se A já entrega, não invente uma B: registre a solução e siga. Leve no máximo quatro decisões, começando pelos pontos de maior peso, com uma recomendação em cada. O resto você decide e informa.

## Fase 3. Resumo rápido (parada obrigatória)

Mostre o resumo no formato de [resumo-do-plano.md](references/resumo-do-plano.md), que cabe em uma tela. Junte as decisões A ou B na mesma mensagem.
- **Com decisões em aberto:** pare e espere a resposta. Use perguntas de múltipla escolha, se a sessão tiver.
- **Sem decisões em aberto, ou se a pessoa disse para decidir por ela:** mostre o resumo, diga o que escolheu e continue no mesmo turno.

Depois desta parada, siga até o fim sem pedir novas aprovações. Só pare de novo se descobrir algo que derruba uma escolha dela.

## Fase 4. Gerar as listas

Siga [listas-completas.md](references/listas-completas.md): tudo o que existe no SWADE existe no cenário, adaptado, ou tem o motivo da ausência anotado. O [conversor](agents/conversor.md) escreve, com os números de [regua-de-numeros.md](references/regua-de-numeros.md). Ordem: regras de ambientação, raças e antecedentes, Complicações, Vantagens, poderes, armas e armaduras, equipamento, veículos, bestiário, Mestre, fichas prontas.

## Fase 5. Rápido e furioso

Leia [rapido-e-furioso.md](references/rapido-e-furioso.md) e siga o [balanceador](agents/balanceador.md). Regra nova que toca o combate só entra depois de passar no `encontro.py`. O que falhar é cortado ou simplificado, mesmo que seja fiel à fonte.

## Fase 6. Livro e entrega

[engenheiro-json](agents/engenheiro-json.md) → [revisor](agents/revisor.md) → [ilustrador](agents/ilustrador.md) → [diagramador](agents/diagramador.md) → [publicador](agents/publicador.md).

O formato padrão é o JSON do SavageTools, e o PDF vem quando a pessoa pedir. Se ela só quiser texto, planilha ou fichas, entregue isso com o mesmo conteúdo.

## Agentes

Leia o arquivo do agente antes de fazer a parte dele: cada um guarda erros que já custaram retrabalho.

| Agente | Quando | Entrega |
|---|---|---|
| [analista](agents/analista.md) | Toda fonte nova, ou "o que falta?" | Identidade, inventário, matriz |
| [pesquisador](agents/pesquisador.md) | Cenário sem documento, ou com lacunas | Dossiê com fontes |
| [planejador](agents/planejador.md) | Fases 2 e 3 | Decisões A e B, resumo, plano |
| [conversor](agents/conversor.md) | Criar ou adaptar conteúdo | Textos-fonte em SWADE |
| [balanceador](agents/balanceador.md) | Depois de cada leva com números | Simulação e ajustes |
| [engenheiro-json](agents/engenheiro-json.md) | Gerar ou corrigir livros | JSON válido |
| [revisor](agents/revisor.md) | Antes de entregar | Problemas com correção |
| [ilustrador](agents/ilustrador.md) | Capas, ícones, mapas | Arte própria ou fornecida |
| [diagramador](agents/diagramador.md) | PDF novo ou queixa de layout | PDF conferido |
| [publicador](agents/publicador.md) | Entregar e guardar | Arquivos e resumo |

Mais referências: [convencoes-swade.md](references/convencoes-swade.md) (orçamentos e tetos), [esquema-json.md](references/esquema-json.md), [estilo.md](references/estilo.md), [licoes.md](references/licoes.md) (leia no começo de um projeto grande).

## Como conduzir

- **Tamanho do pedido.** Uma correção ou uma peça solta ("converta esta raça") vai direto ao agente certo, sem as fases 2 e 3. A Fase 0 vale sempre que houver documento novo.
- **Olhe o que já existe** antes de criar: livros do Projeto, repositório, PDF anterior.
- **Ajuste no meio do trabalho entra na fila.** Não perca nenhum.
- **Mudou um texto-fonte?** Refaça JSON, validação, PDF e pacote. Texto corrigido só na saída volta errado na próxima geração.
- **Trabalho longo:** mantenha um `ESTADO.md` com decisões, caminhos, comandos e pendências.
- **Subagentes** só se a pessoa pedir. Passe o caminho do agente, as entradas, o que não pode mudar e o formato da resposta; dois nunca escrevem no mesmo arquivo. Sem eles, assuma um papel por vez e, ao revisar, leia como se fosse de outra pessoa.

## Ferramentas

| Script | Para quê |
|---|---|
| `cobertura.py` | Todas as listas do SWADE existem e estão jogáveis |
| `encontro.py` | Combate de grupo comparado com o do livro básico |
| `simular.py` | Chance de ferir e duelos |
| `numeros.py` | Tabelas de comparação, tiradas do livro básico da pessoa |
| `matriz.py` | Todo item da fonte tem destino |
| `validar_livros.py` | Esquema do app, vocabulário, referências, dependências |
| `conferir_texto.py` | Texto fora do padrão, inglês sobrando, "por sessão" |
| `conferir_ficha.py` | Pontos de criação e Progressos |
| `texto_ausente.py` | Descrição que sumiu do PDF |

O livro básico é o `swade-core.json` da pessoa (no Projeto, em anexo ou na pasta dela). Ele não acompanha a skill: se não estiver à mão, peça. Ele decide qualquer dúvida de regra: abra e confira, sem confiar na lembrança. `assets/vocabulario.json` tem os tipos e categorias aceitos. `assets/pdf/` é o gerador de PDF (`python3 gerar.py config.json`). `assets/book.schema.json` pode estar velho: a versão atual fica em `github.com/jbrandelero/savagetools` (`src/schema/book.schema.json`).

## Pronto quer dizer

- Todo ponto marcante aparece em jogo, com destaque proporcional ao peso, e você sabe dizer em qual regra, lista ou criatura.
- `cobertura.py` com FALTAS 0 e ERROS 0, matriz sem pendências, validador com ERROS 0.
- `encontro.py` sem avisos nos três encontros-teste do cenário.
- Aviso de uso particular em cada livro e no PDF.
- Entrega dizendo o que é da fonte, o que é criação sua e o que ficou aproximado.
