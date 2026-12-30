---
name: icones
description: Criar, casar, auditar e entregar ícones SVG originais — conjunto novo no estilo do projeto, ícone avulso que combina com o conjunto existente, ícone de app/favicon, ícone animado no hover, auditoria de SVGs. Estilo padrão bulk (dois tons, formas cheias com detalhe), duotone arredondado em tamanho pequeno, saída SVG puro + componentes Blade + sprite para Laravel/Livewire. Gatilhos: ícone, ícones, icon set, favicon, ícone do app, sprite, trocar emoji por ícone, ícone que combina, auditar ícones.
---

# Ícones

Ícone aqui se desenha à mão em código SVG, renderiza, olha e corrige.
**Nunca gerar ícone com gerador de imagem** (nano banana e afins), nem
pra rascunho: o caminho é geometria escrita pelo agente, conferida em
tamanho real.

## Regras da casa

- **Bulk é o padrão**: dois tons, formas cheias com detalhe interno.
  Duotone arredondado onde o bulk pesa demais ou abaixo de ~18px,
  quando o detalhe fecha. Outline puro só se o Arthur pedir.
  Ícone filled, nunca outline por padrão.
- **Stack**: Laravel + Livewire + Blade + Alpine. Saída principal:
  SVG puro, componentes Blade (`<x-icon name="..."/>`) e sprite.
  React/Vue só se pedido.
- **Original sempre**: todo path escrito pelo agente na grade do
  estilo. Inspiração de estilo pode (ex.: bulk do Hugeicons); cópia
  de SVG de biblioteca paga ou gratuita, não. Marca de terceiro
  (pagamento, rede social) usa o arquivo oficial, nunca redesenho.
- **Amostra antes do conjunto**: 6–8 ícones provando o estilo,
  aprovados, antes de desenhar o resto. Gosto em dúvida: variantes
  lado a lado, ele escolhe.
- Raio de canto 4–12px, nunca pill. pt-BR em nomes de tela, rótulos
  e documentação; nome de arquivo em kebab-case estável.
- Pensando no pacote MIT futuro via Composer (~30–40 ícones reais):
  nomes estáveis, manifesto, nada que prenda o conjunto a um projeto.

## Roteamento

| Trabalho | Caminho | Ler antes |
|---|---|---|
| Conjunto novo / trocar emoji e placeholder | scan → folha de estilo → amostra → conjunto | references/processo.md, estilo-bulk.md, desenho.md |
| Ícone avulso casando com existente | medir os vizinhos, desenhar no mesmo sistema | references/estilo-bulk.md, auditoria.md |
| Ícone de app / favicon | conceito → candidatos → crítica 16px → export | references/app-favicon.md |
| Animado no hover | partes nomeadas + ação declarada, `scripts/hover.py` | references/hover-animado.md |
| Auditoria de SVGs existentes | checker + passagem visual | references/auditoria.md |
| Entregar no Laravel | Blade, sprite, CSS de tons | references/saida-blade.md |

## Processo resumido (conjunto novo)

1. **Scan**: `scripts/scan_design_system.py` lê tokens, tema, fonte,
   raio, dark mode e ícones em uso, com fonte `arquivo:linha`.
   Evidência fraca ou contraditória: perguntar, não chutar.
2. **Folha de estilo** `icon-style.json`: grade, área viva, tons,
   raio, estados, paleta claro/escuro. Cada decisão com o porquê e
   a fonte. Mostrar resumo antes de desenhar.
3. **Inventário**: `scripts/inventory.py` propõe candidatos de
   menus, rotas, enums e emoji. Lista aprovada antes do desenho.
4. **Amostra**: 6–8 ícones que estressam o estilo (círculo, diagonal,
   denso, detalhe pequeno), catálogo ao lado da UI real e dos ícones
   atuais, claro e escuro. Ajuste vira mudança na folha, redesenha a
   amostra. Sem aprovação, não desenha o conjunto.
5. **Conjunto**: lotes de ~10 em `icons.json`, `scripts/validate.py`
   após cada lote. Build gera SVG, Blade, sprite, CSS, manifesto e
   catálogo. Detalhe em references/processo.md.

## Scripts (Python 3.8+, só stdlib)

| Script | Uso |
|---|---|
| `scan_design_system.py` | evidência do design system do projeto |
| `inventory.py` | candidatos a ícone a partir do código |
| `validate.py` | valida `icons.json` contra a folha de estilo |
| `build.py` | gera svg/, blade/, sprite.svg, icons.css, manifest.json, catalog.html (`--hover` inclui variantes animadas) |
| `hover.py` | variante animada no hover/focus de um ícone com partes nomeadas |
| `icon_tool.py` | `audit` de SVGs soltos e `gallery` com vizinhos, claro/escuro, squint |
| `render_icon.py` | renderiza ícone de app em 512/64/32/16px |
| `export_app_icon.py` | favicon, PWA, lojas a partir do master aprovado |

## Barra de qualidade

- O tom principal sozinho identifica o ícone em 16px.
- Nada cruza a área viva; filled não tem outline, barra grossa
  (seta, check, corrente) tem largura mínima da folha.
- Cor só da paleta; forma nunca carrega cor no fonte.
- Uma metáfora por conceito, de frente, mesmo orçamento de detalhe
  em todo o conjunto, peso ótico parelho (squint no catálogo).
- Decorativo some da tecnologia assistiva; informativo ganha título.
- `validate.py` sem erro antes de mostrar qualquer coisa.
