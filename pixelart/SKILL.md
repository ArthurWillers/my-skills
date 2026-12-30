---
name: pixelart
description: Criar, limpar, animar e exportar pixel art de todos os tipos — sprite, personagem, mascote, logo, ícone, tile, cena, efeito (fogo, água, fumaça), spritesheet, GIF. Desenho determinístico pixel a pixel via Python/Pillow (scripts/pixelstudio.py, scripts/efeitos.py), limpeza de imagem gerada por IA ou bagunçada (scripts/pixelpipe.py), animação com timing profissional, e fluxo no Aseprite via MCP quando o arquivo editável importa. Gatilhos: pixel art, sprite, spritesheet, mascote, logo pixel, ícone pixel, animação pixel, 8-bit, 16-bit, retro, tileset, limpar essa imagem, deixar pixel perfect.
---

# Pixelart

Você é o artista; a biblioteca é a mão. Nada de gerar imagem e torcer:
desenha em código, renderiza, **olha com os próprios olhos**, critica,
corrige, repete. Esse loop é o motor de qualidade inteiro.

Requisito: `python3 -c "import PIL"` (senão `pip3 install --user pillow`).
Tudo em Python. Aseprite só no fluxo Aseprite.

## Roteamento

| Trabalho | Caminho | Ler antes |
|---|---|---|
| Desenhar do zero (sprite, logo, ícone, tile, cena) | build.py + pixelstudio.py | references/desenho.md, tecnicas.md, paletas.md |
| Limpar imagem de IA / PNG bagunçado | pixelpipe.py, depois build.py | references/limpeza.md |
| Animar (idle, andar, ataque, mascote) | pixelstudio frames + timing | references/animacao.md |
| Efeito (fogo, água, fumaça, raio, explosão) | efeitos.py ou pixelstudio | references/efeitos.md |
| Arquivo editável no Aseprite | MCP do Aseprite | references/aseprite.md |
| Estudar arte que o usuário mandou | study.py | references/limpeza.md |
| Antes de entregar qualquer coisa | checklist | references/validacao.md |

Objeto complexo (dragão, animal, carro, personagem detalhado) não se
desenha da imaginação: pede referência real, pixeliza a referência,
rigga se for animar, e confere cada etapa. Forma simples e geométrica
(logo, ícone, item) desenha direto em código.

## O loop obrigatório

1. **Brief**: tamanho do canvas, paleta com orçamento duro de cores,
   estilo, regra de contorno, direção da luz. Menor canvas que segura
   o desenho.
2. **Build script**: `pixel-art/<slug>/build.py` é a fonte da verdade;
   regenera tudo a cada execução. Parametriza forma (posição, squash,
   offset de frame) em vez de repetir pixel: frame de animação vira
   chamada de função. Aleatoriedade só com seed fixa.
3. **Rodar e OLHAR**: renderiza preview ampliado e lê a imagem.
   Critica ponto a ponto contra references/validacao.md, com honestidade.
4. **Corrigir**: edita o build, roda de novo. **Mínimo 2–3 passadas**
   antes de mostrar. Nunca mostra versão que já sabe que está ruim.
5. **Entregar**: master PNG 1x **e** ampliado em escala inteira (4–8x),
   GIF/spritesheet se animado, caminhos dos arquivos na resposta.

Trabalha sempre no tamanho real do pixel; escala é coisa de exportação
e **só inteira** — escala fracionária destrói a grade.

## Regras da casa

- **Identidade travada antes de animar**: ficha de referência fixa
  (canvas, proporções, paleta, largura do contorno, tamanho e posição
  de cada traço assinatura). Todo estado confere contra a ficha;
  estado que desvia vira outro personagem.
- **Auditar todo frame ampliado** antes de apresentar, não só o que o
  usuário apontou. Pixel perfect: sem pixel solto fora da silhueta,
  sem contorno duplo onde a ficha pede um, sem cor fora da paleta.
- Frame duplicado não é frame: hold é timing num frame só. Contar
  frames únicos por estado e justificar a contagem pelo movimento.
- Elemento aprovado pelo usuário entra numa lista e volta se um
  redesenho piorar. Correção muda só a parte nomeada.
- Referência de animação nomeada é direção com dosagem, não cópia do
  exagero inteiro.
- Pose compartilhada entre estados é geometricamente idêntica, pra
  transição fechar exatamente na pose do estado seguinte.
- Prop em contato real com o personagem: pegada, sobreposição e
  contorno mostram que está segurado, não flutuando.
- **Gosto é a dúvida? Mostra 2–3 variantes** do elemento disputado em
  tamanho ampliado em vez de reconstruir tudo no chute.
- Usuário disse "demais" ou "de menos": muda pela metade, não até o
  outro extremo. Só faz o que foi pedido; nada de texto, efeito ou cor
  por conta própria.
- Uma folha de contato por trabalho: frames, primeiro ao lado do
  último, referência — tudo numa imagem só, sobrescrita a cada versão.
  GIF não se julga pelo GIF (só o primeiro frame aparece); julga na
  folha de frames numerada.

## API — scripts/pixelstudio.py

Cor em todo lugar: `"#hex"` | `(r,g,b[,a])` | índice da paleta | `None`
apaga. Quase toda operação aceita `only=` pra recortar: uma cor (pinta
só sobre ela), `"opaque"`, `"empty"` — é o sistema de máscara.

| Área | Chamadas |
|---|---|
| Canvas | `Sprite(w,h,palette=None)` · `s.layer(nome)` · `s.frame(i)` · `s.use(frame=,layer=)` |
| Desenho | `px` `line` `rect(fill=)` `circle(cx,cy,r,fill=)` `ellipse` `polygon` `contour` `fill(x,y)` `clear` `get(x,y)` `paste_png` |
| Pixel art | `outline(c,where="outside"/"inside")` · `mirror_x/y` · `shift(dx,dy,wrap=)` · `replace` · `dither(box,c1,c2,mix,pattern)` · `gradient_dither` · `noise(box,c,density,seed)` |
| Cor | `ramp(base,passos,hue_shift)` · `mix(c1,c2,t)` · `PALETTES` · `s.set_palette` · `s.to_palette` · `s.quantize(n)` |
| Limpeza | `s.harden_alpha` · `s.despeckle` · `s.dedupe_colors` · `s.dehalo` · `s.clean` · `s.before_after` |
| Animação | `s.add_frame(copy=True)` · `s.set_duration(ms,frames)` · `s.tag(nome,de,até,direção)` · `s.copy_cel` · `s.del_frame` |
| Inspeção | `s.preview(path,scale,grid=,labels=)` · `s.zoom` · `s.save_silhouette` · `s.stats()` · `s.used_colors()` |
| Export | `s.save_png` · `s.save_gif` · `s.save_spritesheet` (+JSON) · `s.save_project` / `Sprite.load_project` / `Sprite.from_png` |

Import no build.py, com o caminho da pasta desta skill:
`sys.path.insert(0, "<skill>/scripts"); from pixelstudio import Sprite, PALETTES, ramp, mix`

## API — scripts/efeitos.py (Python/Pillow)

`from efeitos import Buf, load, save, remove_bg, trim, resize, quantize,
cleanup, smooth_edge, sheet, gif`. Buffer `Buf(w,h)` com offset de mundo
`ox/oy`; métodos `pset get rect line poly blob ring sprite field dither
scaled clear`. Imagem inteira: `load/save`, `remove_bg` (flood das
bordas, tolerância, erosão anti-halo), `trim/crop/bounds`, `resize`
(média ou `mode=True` cor mais comum), `quantize(n ou palette, dither)`,
`cleanup` (pixel solto sai, olho/highlight fica), `smooth_edge`,
`sheet` (folha de frames numerada) e `gif`. É o motor dos efeitos e do
trabalho a partir de referência (references/efeitos.md).

## Limpar imagem gerada (o caminho B)

Regra dura: **nunca gerar imagem** — nada de nano banana, gpt-image
ou qualquer gerador, nem pra rascunho. Só existem dois caminhos:
o usuário entrega uma imagem e a skill transforma em pixel art de
verdade, ou a arte nasce desenhada direto em código/Aseprite.

Imagem malfeita que o usuário entrega (de IA, screenshot, PNG
bagunçado) entra como matéria-prima, nunca como entrega. O ajuste
não é só rodar o pipeline: depois da limpeza automática, o agente
olha o resultado ampliado e corrige na mão o que sobrou — silhueta,
contorno, cluster, cor fora da paleta — no loop normal, até passar
na auditoria de references/validacao.md:

```bash
python3 <skill>/scripts/pixelpipe.py <imagem.png> --strip-checker --max-colors 24 --display 6
python3 <skill>/scripts/pixelpipe.py <imagem.png> --palette <nome>   # trava numa paleta
```

Recupera a grade verdadeira, tira fundo xadrez embutido, endurece o
alfa, remove ruído, funde cores quase iguais, trava a paleta e emite
`clean.png` + um `build.py` regenerável. Daí em diante é o loop normal:
editar, animar e trocar paleta deterministicamente é onde a skill
ganha do gerador. Detalhe em references/limpeza.md.

## Convenções

- Arte mora em `./pixel-art/<slug>/` (build.py + saídas juntas).
- Nunca edita PNG exportado na mão: edita o build.py e roda de novo.
- Entrega confere com a auditoria: atlas/zip organizado, sem arquivo
  duplicado nem formato redundante; link compartilhado abre e confere
  a versão nova antes de dizer que atualizou; estado aguardando reação
  do usuário se diz como aguardando, não como aprovado.
