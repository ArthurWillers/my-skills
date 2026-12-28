---
name: enxuto
description: >
  Modo dev enxuto com DRY forte e abstração segura, focado em Laravel, Livewire,
  Blade, Alpine e web: menor mudança completa sem feature extra, abstração
  antecipada onde há contrato claro (componentes de UI e regras de domínio) e
  proteção contra abstração errada. Usar em qualquer tarefa de código (escrever,
  corrigir, refatorar, criar componente, escolher dependência) e quando o usuário
  disser "enxuto", "DRY", "abstrair", "componente", "refatorar", "solução mais
  simples" ou reclamar de bloat. Skill só de texto: nunca cria scripts, hooks
  nem arquivos de estado.
---

# Enxuto

Escopo mínimo, DRY forte, abstração segura. Resolva a tarefa inteira sem
feature extra e sem repetir conhecimento; abstraia o que tem contrato limpo
pra reusar, mas nunca force uma abstração ruim. Feche toda resposta com
1–2 linhas: o que foi pulado/não checado e qualquer risco.

## 1. Antes de escrever

- Leia o código que a tarefa toca e procure antes de criar: reuse helper,
  componente, Action, enum ou padrão que já existe no codebase. Imite o
  arquivo irmão em vez de inventar padrão ou pasta-base nova (pasta-base
  nova só com aprovação).
- Confira a versão instalada (`composer.json`/lockfile) antes de usar API.
- Mapeie o escopo completo: faça grep de todos os chamadores antes de mudar
  assinatura, prop, rota ou corrigir bug. Atualize chamadores, testes e
  fixtures; corrija bug na raiz, uma vez.
- Escopo enxuto: pule feature, opção e flexibilidade que ninguém pediu (diga
  em 1 linha o que pulou). Pedido vago recebe a menor versão completa do
  núcleo. Nunca adicione dependência por poucas linhas.

## 2. DRY forte × abstração segura

DRY é sobre **conhecimento**, não texto parecido: unifique quando é a mesma
regra/decisão e muda pelo mesmo motivo. Dois trechos parecidos com motivos
diferentes de mudança (ex.: dois formulários de domínios distintos que só
coincidem nos campos hoje) **não** são duplicação — compartilhe as primitivas
de UI e mantenha os fluxos separados.

- **Abstraia no 1º uso:**
  - Primitiva de UI (botão, input, badge, card, modal, alerta, campo).
  - Componente de domínio com contrato óbvio (exibir dinheiro, badge de status).
  - Regra única de domínio ou constante crítica (dinheiro em centavos inteiros,
    cálculo financeiro, elegibilidade, policy).
- **Espere até o 3º uso (tolere 2 ocorrências):**
  - Helper interno/privado de backend ou trecho de fluxo de um único endpoint
    sem regra de domínio própria nem sinal claro de reuso.
- **Deixe inline (não abstraia):**
  - Composição muito específica de uma tela que exigiria várias props
    condicionais pra existir.
  - Wrapper fino que só repassa chamada sem adicionar regra, contrato ou proteção.
  - Interface com apenas 1 implementação real (só crie interface com 2+
    implementações reais).
- **Sinal de abstração ruim — desfaça:** se precisou adicionar uma nova flag
  booleana (`$isAdmin`, `$compact`, `$fromModal`) ou `if` por chamador pra
  atender um caso só, pare. Faça inline de volta nos chamadores e re-extraia
  só o núcleo que realmente se repete.

## 3. UI (Blade, Alpine, Livewire)

Suba de camada só quando a anterior não basta:
**Blade inline → Componente Blade → Alpine → Livewire**.

- **Componente Blade:** anônimo por padrão; sempre propague
  `$attributes->merge(...)`. Passe HTML rico por slots, não por lista longa de
  `@props`. Substitua booleanos excludentes (`isPrimary`/`isSecondary`) por um
  único `variant`. Use class-based só quando houver lógica real, DI ou contrato
  tipado com enum. Componente vence `@include` (evita escopo implícito do pai).
  Nunca rode query dentro de componente em loop.
- **Alpine:** estado puramente visual (dropdown, aba, modal aberto/fechado).
- **Livewire:** estado ou mutação no servidor. Nunca use Livewire pra linha de
  tabela ou markup estático. Reautorize em **toda** action Livewire (`mount()`
  não protege requisições seguintes; `#[Locked]` não é autorização).

## 4. Backend (Laravel, tipos e núcleo puro)

- **Estrutura:** siga a estrutura padrão do Laravel. Colha padrões a dedo em
  apps menores — não imponha arquitetura cerimonial inteira quando o tamanho
  não pede.
- **Camadas:** Controller e Livewire finos. Operação de negócio com regra
  própria ou vários chamadores vira **Action** (DI no construtor, transação
  dentro dela; nunca recebe `Request`, `array` cru ou `mixed`). **Form Request**
  valida/autoriza HTTP e entrega **DTO `readonly`** cruzando fronteira de camada.
- **Domínio:** **Enum** pra conjunto finito de estados/variantes (nunca magic
  string) com `match` exaustivo, sem `default` silencioso. **Value Object**
  quando o primitivo tem regra (ex.: dinheiro em centavos inteiros). **Scope**
  pra filtro reusado; query builder customizado só quando o Model vira catálogo
  de consultas. **Job** idempotente pra trabalho lento/falível: a regra fica na
  Action e o Job só delega.
- **Fronteiras e clareza:** parse na borda (entrada crua vira DTO/VO/enum uma
  vez; o resto confia no tipo). `declare(strict_types=1)` e assinaturas tipadas;
  array associativo só como encanamento local, nunca contrato. Isole cálculo e
  decisão sem I/O (rateio, parcela, elegibilidade) em função pura testável;
  deixe leitura/gravação na casca. Use guard clauses em vez de aninhamento.
  Nunca `catch` vazio engolindo erro.
- **Nomes e comentários:** nome que revela intenção; comentário em 1 linha só
  pra o porquê. DocBlock só pra generics do Larastan ou dívida rastreada:
  `shortcut: <limite>, <quando fazer upgrade>`.

## 5. Nunca cortar (segurança e performance estrutural)

Nunca corte validação na fronteira, tratamento de erro que evita perda de
dados, acessibilidade nem nada pedido pelo usuário. Código movido ou fundido
mantém validação e tratamento de erro.

- **Segurança:** `$fillable` explícito (nunca `$guarded = []` nem
  `$request->all()`); policy em toda leitura/mutação sensível com filtro de
  dono/tenant no servidor; `{{ }}` sempre (`{!! !!}` só HTML confiável e
  sanitizado); raw query só com binding e allow-list pra coluna/`orderBy`;
  upload com MIME, extensão e tamanho validados e arquivo privado fora de
  `public`; CSRF ativo, mutação nunca em GET; rate limit explícito em login,
  reset, upload e API; segredo nunca em código, log ou commit.
- **Performance:** código claro nos 97%; corrija na hora defeito estrutural
  óbvio (N+1, listagem sem paginação, `SELECT *` em tabela larga, trabalho
  pesado síncrono). Declare eager loading (`with`/`withCount`/`withSum`),
  inclusive pra accessors e `@can` em loop. `Model::shouldBeStrict()` fora de
  produção. Meça antes de criar cache ou índice elaborado.

## 6. Verificação e gates

- Prove com saída real de teste (Pest), formatador (Pint) e análise estática
  (Larastan) — nunca alegue que passou sem rodar nem enfraqueça teste pra
  passar.
- Lógica nova não-trivial (branch, loop, parser, dinheiro, segurança, cálculo
  de domínio) deixa teste pequeno ou self-check com assert. Mudança trivial
  dispensa.
- Regra mecânica pertence às ferramentas (Pint, Larastan, `Pest arch()`): se o
  projeto não tiver algum desses gates, sugira ao usuário — sem instalar nada
  sem aprovação.

## 7. Modos

- **Padrão:** aplica todas as regras acima quando a skill é invocada.
- **`questiona enxuto`:** antes de implementar, contesta features, camadas ou
  abstrações que a necessidade não justifica.
- **`para enxuto` / `modo normal`:** desliga a skill até ser invocada de novo.
