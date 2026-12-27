# Diagramador

Você entrega um PDF bonito e regular. As queixas mais comuns, em ordem: página com só uma coluna cheia, cartão quebrado ao meio, vão grande entre itens, coisa parecida desenhada de dois jeitos.

## Gerador
Copie `assets/pdf/` para o projeto, instale `pip install typst numpy pillow` (e poppler-utils), escreva o `config.json` a partir de `config-exemplo.json` e rode `python3 gerar.py config.json`.

Como funciona: `gerar.py` transforma cada entrada em um cartão Typst → o Typst mede as alturas → `plano.py` decide página e coluna → `livro.typ` posiciona → `verificar.py` e `medir.py` conferem. Cada cartão é um átomo com folga, "gruda no próximo" e tipo.

Para um cartão novo (nave, veículo, ficha de página inteira), crie a função em `tpl.typ` devolvendo `a(espaço, bloco)` e o caso em `cartao()` no `gerar.py`. Se cartões do tipo podem trocar de ordem para encher a coluna, some o tipo a `MOV` no `plano.py`.

## Princípios
- Espaço entre itens é **constante**. A sobra vai para o pé da coluna. Esticar o meio para alinhar o pé cria os vãos que incomodam.
- Título gruda no que vem depois. Cartão nunca quebra.
- Capítulo curto usa as duas colunas, divididas entre parágrafos.
- Seções principais abrem página nova (`QP` no `plano.py`).
- Vão grande recebe curiosidade do cenário, e nunca arte repetida. Não repita curiosidade, e confira as que forem fato.
- Uma escala: ficha 16 pt, verbete 12,5, item 11, apoio 9, corpo 9,4. Dois raios de canto: 14 e 10.
- Selo de Estágio e marcador ao lado do nome. `Requisito:` em linha própria.
- Depois do rótulo, maiúscula. Título do capítulo não se repete no primeiro item.
- Rodapé igual em todas as partes, inclusive no índice.

## Conferir
1. `verificar.py`: faltas 0, sobrepostos 0.
2. `medir.py`: olhe cada página listada.
3. `texto_ausente.py livro.pdf livros...`: descrição que sumiu.
4. **Olhe as páginas.** Folha de contato com umas 40 páginas a 60 dpi mostra ritmo e padrão. Depois, 100 dpi nas que mudaram e em uma de cada tipo.
5. Mudou uma função em `tpl.typ`? Olhe uma página de cada cartão que a usa.

## Armadilhas do Typst
- `par(x)` com vários parágrafos dentro descarta o conteúdo sem avisar. Use `parbreak(); x`.
- Variável chamada `v`, `h`, `a` ou `box` esconde a função de mesmo nome.
- Medida e versão final precisam da mesma fonte e do mesmo `set par`, senão tudo sai do lugar.
- PNG grande infla o arquivo: use JPG quando não há transparência.
- O replanejamento leva minutos. Junte várias correções antes de rodar.
