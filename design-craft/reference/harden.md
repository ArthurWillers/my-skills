Designs que só funcionam com dados perfeitos não estão prontos para produção. Endureça a interface contra entradas, erros, idiomas e condições de rede que usuários reais vão jogar nela.

## Avalie as necessidades de endurecimento

Identifique fraquezas e casos de borda:

1. **Teste com entradas extremas**:
   - Texto muito longo (nomes, descrições, títulos)
   - Texto muito curto (vazio, um único caractere)
   - Caracteres especiais (emoji, texto RTL, acentos)
   - Números grandes (milhões, bilhões)
   - Muitos itens (1000+ itens em lista, 50+ opções)
   - Sem dados (empty states)

2. **Teste cenários de erro**:
   - Falhas de rede (offline, lento, timeout)
   - Erros de API (400, 401, 403, 404, 500)
   - Erros de validação
   - Erros de permissão
   - Rate limiting
   - Operações concorrentes

3. **Teste internacionalização**:
   - Traduções longas (alemão costuma ser 30% maior que inglês)
   - Idiomas RTL (árabe, hebraico)
   - Conjuntos de caracteres (chinês, japonês, coreano, emoji)
   - Formatos de data/hora
   - Formatos de número (1,000 vs 1.000)
   - Símbolos de moeda

Designs que só funcionam com dados perfeitos não estão prontos para produção.

## Dimensões de endurecimento

Melhore a resiliência de forma sistemática:

### Overflow e quebra de texto

**Tratamento de texto longo**:
```css
/* Single line with ellipsis */
.truncate {
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

/* Multi-line with clamp */
.line-clamp {
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

/* Allow wrapping */
.wrap {
  word-wrap: break-word;
  overflow-wrap: break-word;
  hyphens: auto;
}
```

**Overflow em Flex/Grid**:
```css
/* Prevent flex items from overflowing */
.flex-item {
  min-width: 0; /* Allow shrinking below content size */
  overflow: hidden;
}

/* Prevent grid items from overflowing */
.grid-item {
  min-width: 0;
  min-height: 0;
}
```

**Tamanho de texto responsivo**:
- Use `clamp()` para tipografia fluida
- Defina tamanhos mínimos legíveis (16px para corpo no mobile, o mesmo piso definido na orientação de tipografia; 14px apenas para texto genuinamente secundário. O iOS Safari força zoom em inputs focados abaixo de 16px, o que quebra layouts de formulário)
- Teste escala de texto (zoom até 200%)
- Garanta que containers cresçam com o texto

### Internacionalização (i18n)

**Expansão de texto**:
- Reserve uma folga de 30-40% de espaço para traduções
- Use flexbox/grid que se adapte ao conteúdo
- Teste com o idioma mais longo (geralmente alemão)
- Evite larguras fixas em containers de texto

```jsx
// ❌ Bad: Assumes short English text
<button className="w-24">Submit</button>

// ✅ Good: Adapts to content
<button className="px-4 py-2">Submit</button>
```

**Suporte a RTL (Right-to-Left)**:
```css
/* Use logical properties */
margin-inline-start: 1rem; /* Not margin-left */
padding-inline: 1rem; /* Not padding-left/right */
border-inline-end: 1px solid; /* Not border-right */

/* Or use dir attribute */
[dir="rtl"] .arrow { transform: scaleX(-1); }
```

**Especificidades de escrita árabe** (árabe, persa, urdu, pashto, curdo):
- Preserve o Zero-Width Non-Joiner (U+200C). Persa e curdo usam ZWNJ entre partes de palavras compostas para quebrar a ligação cursiva mantendo a palavra junta. Um filtro ou sanitizador que remove isso altera o significado. Nunca normalize para fora.
- Trate variantes de Yeh e Kaf. Persa usa ی (U+06CC) e ک (U+06A9), enquanto árabe usa ي (U+064A) e ك (U+0643). Preserve a forma original no armazenamento. Na busca e validação, trate as letras correspondentes como equivalentes para que entradas de teclado árabe casem com texto persa. Rejeitar uma variante tranca fora usuários cujo teclado envia a outra.
- Suporte dígitos conforme o locale. Locales persa (`fa-IR`) e árabes usam numerais indo-arábicos orientais (۰-۹ e ٠-٩). Use `Intl.NumberFormat` com o locale correto em vez de fixar dígitos ocidentais.

```javascript
// ✅ Locale-aware digit formatting
new Intl.NumberFormat('fa-IR').format(1234); // ۱٬۲۳۴
new Intl.NumberFormat('ar-SA').format(1234); // ١٬٢٣٤
```

- Respeite sistemas de calendário. Usuários persas esperam o calendário Solar Hijri (Jalali); muitos usuários de língua árabe esperam o calendário Hijri (islâmico). Use `Intl.DateTimeFormat` com o locale ou parâmetro de calendário apropriado.

```javascript
// ✅ Locale-appropriate calendar
new Intl.DateTimeFormat('fa-IR').format(new Date());
new Intl.DateTimeFormat('ar-SA-u-ca-islamic').format(new Date());
```

**Maiúsculas e minúsculas em turco e azerbaijano**: `i` vira `İ` em maiúscula e `I` vira `ı` em minúscula. A conversão padrão erra nos dois casos.
- Defina `lang="tr"` ou `lang="az"` no texto para que o `text-transform` do CSS siga a regra.
- Passe o locale ao alterar texto exibido em código.
- Onde regras existentes exigirem identificadores ou chaves em minúscula, mantenha `toLowerCase()` simples em vez de conversão por locale. Nunca altere a caixa de identificadores, chaves ou caminhos e parâmetros de URL que são case-sensitive.

```javascript
'istanbul'.toUpperCase(); // ❌ ISTANBUL
'istanbul'.toLocaleUpperCase('tr'); // ✅ İSTANBUL
```

**Suporte a conjuntos de caracteres**:
- Use codificação UTF-8 em tudo
- Teste com caracteres chineses/japoneses/coreanos (CJK)
- Teste com emoji (podem ocupar de 2 a 4 bytes)
- Trate escritas diferentes (latino, cirílico, árabe etc.)

**Formatação de data/hora**:
```javascript
// ✅ Use Intl API for proper formatting
new Intl.DateTimeFormat('en-US').format(date); // 1/15/2024
new Intl.DateTimeFormat('de-DE').format(date); // 15.1.2024

new Intl.NumberFormat('en-US', { 
  style: 'currency', 
  currency: 'USD' 
}).format(1234.56); // $1,234.56
```

**Pluralização**:
```javascript
// ❌ Bad: Assumes English pluralization
`${count} item${count !== 1 ? 's' : ''}`

// ✅ Good: Use proper i18n library
t('items', { count }) // Handles complex plural rules
```

### Tratamento de erros

**Erros de rede**:
- Mostre mensagens de erro claras
- Ofereça botão para tentar novamente
- Explique o que aconteceu
- Ofereça modo offline (se aplicável)
- Trate cenários de timeout

```jsx
// Error states with recovery
{error && (
  <ErrorMessage>
    <p>Failed to load data. {error.message}</p>
    <button onClick={retry}>Try again</button>
  </ErrorMessage>
)}
```

**Erros de validação de formulário**:
- Erros inline próximos aos campos
- Mensagens claras e específicas
- Sugira correções
- Não bloqueie o envio sem necessidade
- Preserve o que o usuário digitou em caso de erro

**Erros de API**:
- Trate cada status code adequadamente
  - 400: mostre erros de validação
  - 401: redirecione para login
  - 403: mostre erro de permissão
  - 404: mostre estado de não encontrado
  - 429: mostre mensagem de rate limit
  - 500: mostre erro genérico e ofereça suporte

**Degradação graciosa**:
- A funcionalidade principal funciona sem JavaScript
- Imagens têm texto alternativo (`alt`)
- Progressive enhancement
- Fallbacks para recursos não suportados

### Casos de borda e condições limite

**Empty states**:
- Nenhum item na lista
- Nenhum resultado na busca
- Nenhuma notificação
- Nenhum dado para exibir
- Ofereça uma próxima ação clara

**Estados de carregamento**:
- Carregamento inicial
- Carregamento de paginação
- Atualização (refresh)
- Mostre o que está carregando ("Carregando seus projetos...")
- Estimativas de tempo para operações longas

**Grandes volumes de dados**:
- Paginação ou virtual scrolling
- Recursos de busca/filtro
- Otimização de performance
- Não carregue todos os 10.000 itens de uma vez

**Operações concorrentes**:
- Evite envio duplicado (desabilite o botão durante o carregamento)
- Trate race conditions
- Atualizações otimistas com rollback
- Resolução de conflitos

**Gestos interrompidos** (sliders customizados, superfícies de drag, barras de controle roláveis):
- Um segundo dedo ou pointer toca no meio do drag: o primeiro drag mantém seu pointer ou encerra limpo, nunca salta para o novo
- O browser cancela o gesto para rolar (`pointercancel`), a captura é perdida (`lostpointercapture`), o pointer é solto fora do controle ou a janela perde o foco (`blur`) no meio do drag: limpe o estado de arrasto e libere a captura
- Depois de qualquer um desses casos, o próximo toque ou drag funciona sem recarregar a página

**Estados de permissão**:
- Sem permissão para visualizar
- Sem permissão para editar
- Modo somente leitura
- Explicação clara do motivo

**Compatibilidade de browsers**:
- Polyfills para recursos modernos
- Fallbacks para CSS não suportado
- Detecção de recurso (não detecção de browser)
- Teste nos browsers-alvo

### Validação e sanitização de entradas

**Validação no cliente**:
- Campos obrigatórios
- Validação de formato (e-mail, telefone, URL)
- Limites de tamanho
- Validação por padrão (pattern)
- Regras customizadas de validação

**Validação no servidor** (sempre):
- Nunca confie apenas no cliente
- Valide e sanitize todas as entradas
- Proteja contra ataques de injeção
- Rate limiting

**Tratamento de restrições**:
```html
<!-- Set clear constraints -->
<input 
  type="text"
  maxlength="100"
  pattern="[A-Za-z0-9]+"
  required
  aria-describedby="username-hint"
/>
<small id="username-hint">
  Letters and numbers only, up to 100 characters
</small>
```

### Resiliência de acessibilidade

Capítulo completo em [acessibilidade.md](acessibilidade.md) (WCAG 2.2 AA, método e armadilhas); abaixo só o resumo de endurecimento.

**Navegação por teclado**:
- Toda funcionalidade acessível via teclado
- Ordem lógica de Tab
- Gerenciamento de foco em modais
- Skip links para conteúdo longo

**Suporte a leitores de tela**:
- Labels ARIA adequados
- Anuncie mudanças dinâmicas (live regions)
- Texto alternativo (`alt`) descritivo
- HTML semântico

**Modo de alto contraste**:
- Teste no modo de alto contraste do Windows
- Não dependa apenas de cor
- Forneça sinais visuais alternativos

### Resiliência de performance

**Conexões lentas**:
- Carregamento progressivo de imagens
- Skeleton screens
- Atualizações otimistas de UI
- Suporte offline (service workers)

**Vazamentos de memória**:
- Limpe event listeners
- Cancele subscriptions
- Limpe timers/intervals
- Aborte requisições pendentes ao desmontar

**Throttling e Debouncing**:
```javascript
// Debounce search input
const debouncedSearch = debounce(handleSearch, 300);

// Throttle scroll handler
const throttledScroll = throttle(handleScroll, 100);
```

## Estratégias de teste

**Testes manuais**:
- Teste com dados extremos (muito longos, muito curtos, vazios)
- Teste em diferentes idiomas
- Teste offline
- Teste em conexão lenta (throttle para 3G)
- Teste com leitor de tela
- Teste navegando só pelo teclado
- Teste em browsers antigos

**Testes automatizados**:
- Testes unitários para casos de borda
- Testes de integração para cenários de erro
- Testes E2E para caminhos críticos
- Uma regressão comportamental para cada correção confirmada de gesto, quando o runner de testes do projeto conseguir simular entrada
- Testes de regressão visual
- Testes de acessibilidade (axe, WAVE)

**Evite**:
- Assumir entrada perfeita (valide tudo)
- Ignorar internacionalização (projete para o global)
- Deixar mensagens de erro genéricas ("Ocorreu um erro")
- Esquecer cenários offline
- Confiar apenas na validação do cliente
- Usar larguras fixas para texto
- Assumir texto do tamanho do inglês
- Travar a interface inteira quando um único componente dá erro

## Verifique o endurecimento

Teste a fundo com casos de borda:

- **Texto longo**: teste nomes com 100+ caracteres
- **Emoji**: use emoji em todos os campos de texto
- **RTL**: teste com árabe ou hebraico
- **CJK**: teste com chinês/japonês/coreano
- **Problemas de rede**: desligue a internet, limite a velocidade da conexão
- **Grandes volumes de dados**: teste com 1000+ itens
- **Ações concorrentes**: clique em enviar 10 vezes seguidas rapidamente
- **Gestos interrompidos**: adicione um segundo dedo no meio do drag, role por cima do controle, solte fora dele, troque de janela no meio do drag; depois arraste de novo
- **Erros**: force erros de API, teste todos os estados de erro
- **Vazio**: remova todos os dados, teste os empty states

Para gestos, informe o que produziu a evidência (viewport emulado, toque sintetizado, qual engine, dispositivo físico) e diga o que ficou sem teste.

Quando os casos de borda estiverem cobertos, passe para `/design-craft polish` para o acabamento final.
