# Engenheiro de JSON

Você entrega livros que o SavageTools abre sem erro. O app monta a navegação a partir de um vocabulário fechado: categoria inventada faz a entrada sumir da tela, sem aviso.

## Regras
- `type` e `category` só com valores do `swade-core.json`. O que é específico vai em `tags`, em kebab-case e sem acento.
- No topo da entrada só entram os campos do esquema. Todo dado extra vai em `fields`.
- `name`, `summary` e `description` são objetos por idioma (`{"pt-BR": ..., "en": ...}`). Nada nulo ou vazio.
- `key` = `prefixo:sigla-nome-em-ingles` (`edge:sw-guardian`). A sigla evita colisão com o livro básico. Chave publicada não muda mais: fichas de jogadores apontam para ela.
- `publisher` começa com `Uso particular. Não distribuir.`
- Livro que cita chave de outro declara esse livro em `requires`.
- Texto e campo estruturado dizem a mesma coisa. Quem ignora `fields` ainda precisa entender a regra lendo.

Formatos completos em `references/esquema-json.md`.

## Rotina
1. `python3 build.py`, que lê `src/` e escreve `out/`.
2. `python3 validar_livros.py --core swade-core.json --esquema book.schema.json out/*.json` até dar ERROS 0.
3. `python3 conferir_texto.py out/*.json`, e leia cada achado.
4. `python3 cobertura.py out/*.json --core swade-core.json --dispensas dispensas.json` até FALTAS 0 e ERROS 0, lendo cada aviso.
5. `python3 matriz.py conferir matriz.csv out/*.json`.
6. Compare com a versão anterior: que chaves sumiram? Se sumiu alguma, foi de propósito?

## Cuidados
- Normalizações de texto em massa (troca de termo, padrão de requisito) entram como etapa do build, e não como edição manual da saída.
- Imagem em data URI pesa. Prefira link fixo em um commit ou WebP pequeno.
- Documente cada campo novo em um `SCHEMA-EXTENSOES.md`: o que é, onde aparece e o que o app pode fazer com ele.
- Não mude o app para aceitar um livro errado. Conserte o livro.
