# Formato dos livros

Este é o formato mínimo do SavageTools. O app cresce: o esquema completo está em `assets/book.schema.json`, e ele também aceita árvore de categorias própria (`categories` no livro, `path` na entrada), contadores e montadores (`rules`). Use esses recursos só quando o cenário pedir, e as categorias de `assets/vocabulario.json` no resto.

```json
{"id": "meu-cenario-core", "title": "Meu Cenário: Livro do Jogador", "abbrev": "MC", "languages": ["pt-BR", "en"],
 "version": "1.0", "publisher": "Uso particular. Não distribuir.", "requires": ["swade-core"], "entries": [ ... ]}
```

Campos de topo mais usados em uma entrada: `type, key, id, name, category, rank, requirements, summary, description, tags, image, page, fields`. Campo que não está no esquema é recusado pelo app: dado extra vai em `fields`.

## Por tipo
- **edge:** `rank`, `requirements` ("Novato, Lutar d8+"), `description`, `fields.req`.
- **hindrance:** `category` = `minor`, `major` ou `minor/major`. Se for restrita, a descrição começa com `REQUISITO: X.`
- **power:** `rank`, `fields.pp`, `range`, `duration`. Obrigatório neste fluxo: `base`, com a chave do poder do livro. Úteis: `source`, `alignment`, `upgrades`.
- **bestiary:** `fields.wildCard`, `attributes`, `skills`, `pace`, `parry`, `toughness` ("9 (2)"), `specialAbilities` (uma por linha, `Nome: efeito`), `danger`.
- **weapon / armor / gear:** `fields.damage, ap, range, rof, shots, minStr, weight, cost, armor, parry, notes`.
- **veículo** (`type` `gear`, `category` `ground`, `air` ou `watercraft`; não existe tipo próprio no livro básico): `fields.size, handling, topSpeed, toughness, crew, cost, notes`.
- **ancestry:** `fields.traits` com `code, value, name`. A soma dos valores é +2.
- **regra de ambientação:** `type` `rule`, `category` `setting`. Regra de Mestre: `gm`.
- **rule:** `description` com linhas `ROTULO: texto`.

## Requisitos estruturados (`fields.req`)
Todas as condições da lista valem juntas.

| Forma | Significado |
|---|---|
| `{"rank":"seasoned"}` | Estágio mínimo |
| `{"edge":["a","b"]}` | Qualquer uma das Vantagens |
| `{"trait":["Lutar","Atirar"],"die":8}` | Qualquer um dos traços |
| `{"power":[...]}`, `{"ancestry":[...]}` | Poder ou raça |
| `{"any":[...]}` | Qualquer condição interna |
| `{"text":"..."}` | A mesa confere |

## Extras que valem a pena
- `fields.options`: lista de escolhas `{key, name, rank, text}`, com `fields.edge` apontando quem dá acesso.
- `fields.era` e a tag `era-xx`: época em que a entrada existe. Defina por regras em um arquivo, e não uma a uma.
- `fields.assembly`: peças de uma nave ou veículo pronto.
- Regra de montagem: `requires`, `minHull`, `assemblyPoints`, `grade`.
