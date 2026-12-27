# Rápido e furioso

É a promessa do Savage Worlds, e a primeira coisa que uma conversão estraga. O perigo quase nunca é uma regra ruim: é a soma de dez regras boas.

## As sete travas
1. **Um ataque são duas rolagens:** acertar e ferir. Nada no cenário acrescenta uma terceira ao ataque padrão.
2. **Extra cai com um Ferimento.** Extra com muita Resistência é o erro mais comum: cada +2 corta de um terço a metade dos Ferimentos. Quer um Extra mais duro? Use Resiliente em poucos, e não armadura em todos.
3. **Nada de pontos de vida.** Escudo, blindagem, energia e vida extra viram Resistência, Ferimento ou "ignora o primeiro".
4. **Efeito de condição usa as do livro:** Abalado, Distraído, Vulnerável, Atordoado, Enredado, Preso, Prostrado, Fadiga. Condição nova só se for a cara do cenário, e uma só.
5. **Turno em 30 segundos.** O jogador decide uma coisa, rola e passa. Efeito que manda olhar tabela, contar marcadores ou lembrar de algo no turno alheio vira bônus fixo ou sai.
6. **Bônus somam pouco.** Tetos em `convencoes-swade.md`.
7. **O Mestre controla dez rivais.** Ficha de Extra cabe em cinco linhas. Habilidade que exige memória fica no líder.

## Tradução rápida

| Na fonte | Fica |
|---|---|
| Dano por segundo, veneno que tica | Dano Persistente do livro, ou Fadiga uma vez |
| Vários ataques fracos por turno | CdT, ou uma rolagem com bônus de dano |
| Reação a cada golpe | Uma por rodada, no máximo, ou Aparar maior |
| Defesa ativa (esquiva, bloqueio) | Já está no Aparar, em Esquiva e em Defender |
| Recarga de habilidade em turnos | Por encontro, ou um Bene |
| Resistências e vulnerabilidades em porcentagem | +4 ou -4 no dano |
| Lacaios em massa | Bando, Agrupar, rolagem em grupo |
| Chefe com muita vida | Tamanho, Benes, lacaios que se jogam na frente (Fanáticos) |

## O teste
Monte **três encontros do cenário** e rode `encontro.py`:
1. **Típico:** quatro Novatos, dois Extras por herói e um líder.
2. **Marcante:** a cena que define o cenário, com a regra nova em uso.
3. **Grande:** quatro Veteranos contra o maior perigo do bestiário.

```
python3 scripts/encontro.py --exemplo > encontros.json    # copie o formato e troque os números
python3 scripts/encontro.py encontros.json
```

O script compara com um encontro do livro básico. Limites: até 1,35 vez as rodadas e 1,5 vez as rolagens. Rolagem que a regra nova cobra por turno entra em `extra`. Para uma opção B, rode com e sem ela e mostre a diferença.

A simulação joga sem tática e por isso dura mais que a mesa: a referência fica perto de 9 rodadas, e um combate entre iguais usando sempre Ataque Selvagem cai de 11 para 5. Leia a proporção, e não o número absoluto.

## Quando reprovar
Nesta ordem, até passar:
1. Baixe Resistência ou Armadura dos Extras em 1 ou 2.
2. Corte a rolagem extra da regra nova (efeito automático com ampliação, por exemplo).
3. Troque Cartas Selvagens por Extras.
4. Tire a regra do combate e use-a entre as cenas.
5. Volte para a opção A, e conte à pessoa o motivo com os números.

Combate que reprova por ser curto quase sempre está certo. Só mexa se a cena devia ser o clímax.
