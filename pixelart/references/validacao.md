# Validação — checklist de crítica e armadilhas

Roda em toda passada do loop, ponto a ponto, com honestidade. Achou
defeito, corrige e olha de novo; só mostra quando não achar mais um.
Nunca mostra versão que já sabe que está ruim.

## Silhueta e leitura

- [ ] Lê em preto chapado? Lê em 1x, sem ampliar?
- [ ] Cada parte lê como a forma real dela (coração, não cunha)?
- [ ] Parte parecida com outra está maior/menor/mais escura sem motivo?
- [ ] Abertura lendo como buraco, saliência estranha, parte que devia
      encostar e não encosta?
- [ ] Layout orgânico lendo como cruz/grade/catavento?

## Luz e cor

- [ ] Uma direção de luz só, consistente em todas as partes?
- [ ] Rampa com hue-shift, sem cor morta de só-brilho?
- [ ] Orçamento de cores respeitado, sem quase-duplicata?
- [ ] Profundidade e saturação perto da referência, quando há uma?
- [ ] Mancha de tom sem estrutura por trás? Remove.

## Ofício

- [ ] Pixel perfect: sem pixel solto, sem contorno duplo indevido,
      sem cor fora da paleta, sem meio-alfa na borda.
- [ ] Sem pillow-shading, sem banding, sem dither onde tom chapado lê melhor.
- [ ] Estrutura interna em linha limpa de uma cor, um degrau do entorno.
- [ ] Comparado com a versão anterior: a correção perdeu algo bom?
      Põe as duas lado a lado e olha.
- [ ] Só o que foi pedido; nada de texto/efeito/cor por conta própria.

## Animação

- [ ] Folha de timing escrita antes das poses; holds desiguais.
- [ ] Todo frame auditado ampliado; frames únicos contados.
- [ ] Identidade contra a ficha em todo estado; poses compartilhadas
      idênticas; estados confusíveis comparados lado a lado.
- [ ] Pé plantado sem deslizar; secundário atrasando e assentando.
- [ ] Primeiro frame ao lado do último: loop sem salto.
- [ ] Julgado na folha numerada, não no GIF.

## Exportação (passada final)

- [ ] Master 1x + ampliado em escala inteira; fundo como pedido.
- [ ] Spritesheet com célula/padding declarados; JSON confere com a grade.
- [ ] Pacote sem duplicado nem formato redundante; link aberto e conferido.

## Armadilhas conhecidas

- Escala fracionária em qualquer etapa destrói a grade — só inteira.
- Quantização cega apaga olho e detalhe pequeno: confere o rosto depois.
- Despeckle depois de dither com tolerância alta apaga o dither.
- AA contra fundo transparente contamina a borda ao compor.
- Contorno preto em tudo achata; selout é o padrão.
- Suavizar o golpe com frame extra mata o impacto.
- Desenhar objeto complexo da imaginação: pede referência.
- Editar PNG exportado na mão em vez do build.py/arquivo fonte.
- Mostrar GIF como prova de animação: só o primeiro frame aparece.
