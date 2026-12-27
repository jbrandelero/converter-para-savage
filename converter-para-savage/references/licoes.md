# Lições das migrações anteriores

| O que aconteceu | O que fazer |
|---|---|
| Veículos existiam, mas em um livro onde ninguém os procurava | Coloque o conteúdo no livro que tem o nome dele |
| Faltavam Complicações, regras de Mestre e planetas, notados só pela pessoa | O analista pergunta "o que um fã sentiria falta?" |
| Categorias inventadas deixaram entradas invisíveis no app | Vocabulário fechado, detalhe em `tags` |
| Campo extra no topo da entrada foi recusado pelo app | Dado extra em `fields`, e validar com o esquema atual |
| Livro citava chave de outro sem declarar `requires` | `validar_livros.py` com todos os livros juntos |
| "Uma vez por sessão" veio da fonte em dezenas de entradas | Bene ou encontro; `conferir_texto.py` pega |
| Raças em três capítulos e trilhas confusas | Um capítulo por assunto, e um quadro de passos na abertura |
| Colunas alinhadas no pé às custas de vãos enormes | Espaço constante, sobra no pé |
| Arte da capa repetida para tapar buraco irritou | Curiosidades do cenário, sem repetir |
| Troca de formato apagou descrições inteiras no PDF, sem erro | `texto_ausente.py` e olhar uma página de cada cartão |
| Coordenadas tiradas de um mapa ilustrado estavam erradas | Lista independente de coordenadas |
| Mapa por densidade de pontos quebrou os anéis da galáxia | Modele a fronteira e teste com pontos conhecidos |
| Efeito de uma Vantagem do livro básico lembrado errado | Abrir o livro e conferir |
| Texto corrigido só na saída voltou na geração seguinte | Corrigir em `src/` |
| Trabalho longo perdeu contexto | Anotar plano, caminhos, comandos e pendências em um arquivo do projeto |
| Limite fixo de rodadas reprovava até o livro básico na simulação | Comparar com um encontro de referência, e não com um número |
| Material de fã com selo e envio público misturado com uso particular | Uso particular sempre: aviso no livro e repositório privado |
| Opção "sem alterar" fraca, só para vender a regra nova | A opção A precisa ser jogável; na dúvida, ela ganha |
