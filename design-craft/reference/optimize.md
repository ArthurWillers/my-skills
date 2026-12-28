Performance é um recurso. Identifique o gargalo real DESTA interface, corrija-o e meça depois. Não otimize o que não está lento.

## Avaliar problemas de performance

Entenda a performance atual e identifique os problemas:

1. **Meça o estado atual**:
   - **Core Web Vitals**: notas de LCP, INP, CLS
   - **Tempo de carregamento**: Time to Interactive, First Contentful Paint
   - **Tamanho de bundle**: tamanhos de JavaScript, CSS e imagens
   - **Performance em runtime**: taxa de quadros, uso de memória, uso de CPU
   - **Rede**: contagem de requisições, tamanhos de payload, waterfall

2. **Identifique gargalos**:
   - O que está lento? (Carga inicial? Interações? Animações?)
   - O que está causando isso? (Imagens grandes? JavaScript caro? Layout thrashing?)
   - Quão ruim está? (Perceptível? Incômodo? Bloqueante?)
   - Quem é afetado? (Todos os usuários? Só mobile? Conexões lentas?)

Meça antes e depois. Otimizar sem medir gasta esforço no que não importa.

## Estratégia de otimização

Crie um plano sistemático de melhoria:

### Performance de carregamento

**Otimize imagens**:
- Use formatos modernos (WebP, AVIF)
- Dimensionamento correto (não carregue imagem de 3000px para exibir em 300px)
- Lazy loading para imagens abaixo da dobra
- Imagens responsivas (`srcset`, elemento `picture`)
- Comprima imagens (80–85% de qualidade costuma ser imperceptível)
- Use CDN para entrega mais rápida

```html
<img 
  src="hero.webp"
  srcset="hero-400.webp 400w, hero-800.webp 800w, hero-1200.webp 1200w"
  sizes="(max-width: 400px) 400px, (max-width: 800px) 800px, 1200px"
  alt="Hero image"
/>
```

**Reduza o bundle JavaScript**:
- Code splitting (por rota, por componente)
- Tree shaking (remova código não usado)
- Remova dependências não usadas
- Lazy load de código não crítico
- Use imports dinâmicos para componentes pesados

```javascript
// Lazy load heavy component
const HeavyChart = lazy(() => import('./HeavyChart'));
```

**Otimize CSS**:
- Remova CSS não usado
- CSS crítico inline, o resto assíncrono
- Minifique arquivos CSS
- Use CSS containment para regiões independentes

**Otimize fontes**:
- Use `font-display: swap` ou `optional`
- Faça subset de fontes (apenas os caracteres necessários)
- Faça preload de fontes críticas
- Use fontes de sistema quando apropriado
- Limite os pesos de fonte carregados

```css
@font-face {
  font-family: 'CustomFont';
  src: url('/fonts/custom.woff2') format('woff2');
  font-display: swap; /* Show fallback immediately */
  unicode-range: U+0020-007F; /* Basic Latin only */
}
```

**Otimize a estratégia de carregamento**:
- Recursos críticos primeiro (async/defer nos não críticos)
- Preload de assets críticos
- Prefetch das próximas páginas prováveis
- Service worker para offline/cache
- HTTP/2 ou HTTP/3 para multiplexação

### Performance de renderização

**Evite layout thrashing**:
```javascript
// ❌ Bad: Alternating reads and writes (causes reflows)
elements.forEach(el => {
  const height = el.offsetHeight; // Read (forces layout)
  el.style.height = height * 2; // Write
});

// ✅ Good: Batch reads, then batch writes
const heights = elements.map(el => el.offsetHeight); // All reads
elements.forEach((el, i) => {
  el.style.height = heights[i] * 2; // All writes
});
```

**Otimize a renderização**:
- Use a propriedade CSS `contain` para regiões independentes
- Minimize a profundidade do DOM (mais raso é mais rápido)
- Reduza o tamanho do DOM (menos elementos)
- Use `content-visibility: auto` para listas longas
- Scroll virtual para listas muito longas (react-window, TanStack Virtual)

**Reduza paint e composite**:
- Use `transform` e `opacity` para movimento confiável, mas permita blur, filtros, máscaras, clip paths, sombras e mudanças de cor quando criarem acabamento significativo
- Evite animar casualmente propriedades que disparam layout (`width`, `height`, `top`, `left`, margens)
- Use `will-change` com parcimônia para operações sabidamente caras
- Limite áreas caras de paint para efeitos de blur/filtro/sombra (menor e isolado é mais rápido)

### Performance de animação

**Aceleração por GPU**:
```css
/* ✅ GPU-accelerated (fast) */
.animated {
  transform: translateX(100px);
  opacity: 0.5;
}

/* ❌ CPU-bound (slow) */
.animated {
  left: 100px;
  width: 300px;
}
```

**60fps estáveis**:
- Mire em 16ms por frame (60fps)
- Use `requestAnimationFrame` para animações em JS
- Aplique debounce/throttle em handlers de scroll
- Use animações CSS quando possível
- Evite JavaScript longo rodando durante animações

**Intersection Observer**:
```javascript
// Efficiently detect when elements enter viewport
const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      // Element is visible, lazy load or animate
    }
  });
});
```

### Otimização de React/frameworks

**Específico de React**:
- Use `memo()` para componentes caros
- `useMemo()` e `useCallback()` para cálculos caros
- Virtualize listas longas
- Faça code split das rotas
- Evite criar funções inline no render
- Use o React DevTools Profiler

**Independente de framework**:
- Minimize re-renders
- Aplique debounce em operações caras
- Memoize valores calculados
- Carregue rotas e componentes sob demanda (lazy load)

### Otimização de rede

**Reduza requisições**:
- Combine arquivos pequenos
- Use sprites SVG para ícones
- Embuta inline pequenos assets críticos
- Remova scripts de terceiros não usados

**Otimize APIs**:
- Use paginação (não carregue tudo)
- GraphQL para pedir só os campos necessários
- Compressão de resposta (gzip, brotli)
- Cabeçalhos de cache HTTP
- CDN para assets estáticos

**Otimize para conexões lentas**:
- Carregamento adaptativo conforme a conexão (navigator.connection)
- Atualizações otimistas de UI
- Priorização de requisições
- Progressive enhancement

## Otimização de Core Web Vitals

### Largest Contentful Paint (LCP < 2.5s)
- Otimize imagens de hero
- Coloque CSS crítico inline
- Faça preload de recursos-chave
- Use CDN
- Server-side rendering

### Interaction to Next Paint (INP < 200ms)
- Quebre tarefas longas
- Adie JavaScript não crítico
- Use web workers para computação pesada
- Reduza tempo de execução de JavaScript

### Cumulative Layout Shift (CLS < 0.1)
- Defina dimensões em imagens e vídeos
- Não injete conteúdo acima de conteúdo existente
- Use a propriedade CSS `aspect-ratio`
- Reserve espaço para anúncios/embeds
- Evite animações que causem deslocamentos de layout

```css
/* Reserve space for image */
.image-container {
  aspect-ratio: 16 / 9;
}
```

## Monitoramento de performance

**Ferramentas para usar**:
- Chrome DevTools (Lighthouse, painel Performance)
- WebPageTest
- Core Web Vitals (Chrome UX Report)
- Analisadores de bundle (webpack-bundle-analyzer)
- Monitoramento de performance (Sentry, DataDog, New Relic)

**Métricas-chave**:
- LCP, INP, CLS (Core Web Vitals; INP substituiu FID em março de 2024)
- Time to Interactive (TTI)
- First Contentful Paint (FCP)
- Total Blocking Time (TBT)
- Tamanho de bundle
- Contagem de requisições

Meça em dispositivos reais com condições reais de rede. Chrome no desktop com conexão rápida não é representativo.

**Evite**:
- Otimizar sem medir (otimização prematura)
- Sacrificar acessibilidade por performance
- Quebrar funcionalidade enquanto otimiza
- Usar `will-change` em tudo (cria novas camadas, consome memória)
- Fazer lazy load de conteúdo acima da dobra
- Otimizar micro-otimizações ignorando problemas maiores (otimize primeiro o maior gargalo)
- Esquecer a performance mobile (geralmente dispositivos e conexões mais lentos)

## Verificar melhorias

Teste se as otimizações funcionaram:

- **Métricas antes/depois**: Compare pontuações do Lighthouse
- **Monitoramento de usuário real**: Acompanhe melhorias para usuários reais
- **Dispositivos diferentes**: Teste num Android básico, não só num iPhone topo de linha
- **Conexões lentas**: Limite para 3G e teste a experiência
- **Sem regressões**: Garanta que a funcionalidade continua funcionando
- **Percepção do usuário**: *Parece* mais rápido?

Quando os números sentidos pelo usuário se moverem, passe para `/design-craft polish` para o acabamento final.
