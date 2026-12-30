# Processo — scan, estilo, amostra, conjunto

O centro do trabalho é casar com o sistema que o projeto já tem:
ler o que ele diz de cor, forma, peso e tipo, virar isso numa folha
de estilo explícita, provar em poucos ícones e só então desenhar tudo.
Arquivos de trabalho em `.icon-work/` na raiz do projeto; a fonte
final (`icons.json` + `icon-style.json`) mora junto da saída gerada.
Nunca editar arquivo gerado na mão.

## 1. Scan do design system

```bash
python3 <skill>/scripts/scan_design_system.py . --json .icon-work/scan.json
python3 <skill>/scripts/inventory.py . --json .icon-work/inventory.json
```

O scan reporta evidência com fonte `arquivo:linha`: tokens de cor por
papel, raio e borda, estratégia de dark mode, tema Tailwind, fontes,
arredondamento dos componentes, bibliotecas de ícone em uso (imports,
mais usados, tamanho) e uma lista de **lacunas**. Ele encontra
evidência, não decide: abrir o arquivo de tokens e um ou dois
componentes reais (nav, botão) pra confirmar. Screenshot que o
Arthur mandou também é evidência: filled ou outline, peso, canto,
tons, volume.

Evidência **suficiente**: cor da marca, neutros, arredondamento da
UI e o estilo de ícone atual ou uma linguagem visual clara.
**Fraca ou contraditória** (sem token, sem tema, duas bibliotecas
brigando): dizer em poucas linhas o que achou e o que falta, e
perguntar com opções — estilo (padrão da casa: bulk), cores da marca,
canto, claro/escuro, referências. Não chutar.

Perguntar só o que o scan não resolveu, num lote curto: onde os
ícones aparecem (menu, botão, tipo, estado vazio, app), tamanhos,
temas, nome e lugar do pacote. Dizer o que foi inferido pra ele
poder corrigir.

## 2. Folha de estilo

`icon-style.json` deriva cada parâmetro da evidência: grade (24),
área viva (20), pintura filled, tons (`detail` identifica, `body` é
a massa), raio externo/interno, estados (default, hover, active,
disabled), tamanhos, paleta por tema, seletor de dark mode e o bloco
`context` (fonte, raio da UI, superfícies) que o catálogo usa pra
mostrar os ícones num mock da UI real.

Cada decisão ganha um porquê com fonte:
`{"decision": "raio 2.5", "because": "--radius é 0.75rem; ~0.2x na grade 24", "source": "app.css:14"}`.
Cor vinda de token guarda o token junto, pra o CSS gerado usar
`var(--token, #hex)` e acompanhar mudança futura.

Mostrar resumo legível (decisão × porquê) antes de desenhar.

**Coerência com o que existe**: se o projeto já usa biblioteca pros
ícones genéricos, os novos sentam do lado como uma família só —
mesma grade, mesmo peso visual, mesmo canto. Não redesenhar os
genéricos (fechar, chevron, mais, busca) sem pedido; o conjunto novo
cobre o que falta.

## 3. Inventário

Do `inventory.py`: candidatos agrupados por área (navegação, tipos,
status, ações, estados vazios), nome kebab-case estável e rótulo
pt-BR, emoji e placeholder marcados pra trocar, marca de terceiro
marcada pra rota do arquivo oficial, genéricos da biblioteca fora.
Lista aprovada ou editada pelo Arthur antes do desenho.

## 4. Amostra aprovada

Desenhar **6–8 ícones** da lista escolhidos pra estressar o estilo:
um com círculo, um com diagonal, um denso, um que pede detalhe
pequeno. Ler estilo-bulk.md e desenho.md antes.

```bash
python3 <skill>/scripts/validate.py .icon-work/sample/icons.json
python3 <skill>/scripts/build.py .icon-work/sample/icons.json --out .icon-work/sample --catalog-only
```

O catálogo mostra a amostra claro/escuro, tamanhos reais, ao lado de
texto. Olhar primeiro (renderizar e ler a imagem), corrigir o que
está fora, e só então mostrar. Ajuste pedido ("mais grosso", "menos
redondo", "dois tons em vez de um") vira mudança na folha de estilo,
redesenha a amostra, repete até aprovar. **Não desenhar o conjunto
inteiro antes da aprovação.** Gosto em dúvida: variantes lado a lado.

## 5. Conjunto e build

Restante em lotes de ~10, validando após cada lote:

```bash
python3 <skill>/scripts/validate.py icones/icons.json
python3 <skill>/scripts/build.py icones/icons.json --out icones
```

Saída: `svg/` (cor resolvida, pra `<img>`, e-mail, ferramenta de
design), `blade/` (componente por ícone + despachante), `sprite.svg`,
`icons.css` (tons por estado/tema), `manifest.json`, `catalog.html`.
Trocar emoji/placeholder do inventário só se ele pediu.

## 6. Revisão e entrega

Abrir o catálogo e convidar comentário. "Esse tá estranho" edita só
os afetados (ou a folha, se for global) e rebuilda com `--only`;
mudança na folha afeta todos, rebuilda tudo. Entregar dizendo onde
mora a fonte e a saída, como usa um ícone (uma linha), como estado e
dark mode funcionam, como adiciona ícone depois e o que ficou aberto.

Sem projeto aberto (pasta vazia, ícones pra apresentação): pular o
scan, perguntar o básico e gerar SVG puro.
