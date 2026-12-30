# Dados estruturados (JSON-LD)

JSON-LD é o formato. Descreva conteúdo visível e verdadeiro; tipo
inventado pra caçar rich result é spam e pode render ação manual.
Sintaxe válida não garante exibição — elegibilidade quem decide é o
buscador, e isso se declara no relatório.

## Básico (modo simples)

Home: `Person` + `WebSite`. Artigo: `BlogPosting`. Projeto:
`SoftwareSourceCode` ou `CreativeWork` quando descreve de verdade.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Person",
  "name": "Nome Completo",
  "url": "https://exemplo.com/",
  "sameAs": ["https://github.com/usuario"]
}
</script>
```

`BlogPosting` mínimo honesto: `headline`, `datePublished`,
`dateModified` real, `author` (Person com url), `mainEntityOfPage`,
`image` absoluta se existir.

## Validação
- Todo bloco tem `@context` e `@type` (container `@graph` não precisa
  de `@type` próprio; as entradas herdam o `@context`).
- URL sempre absoluta. Data em ISO 8601. Sem texto placeholder.
- Propriedade obrigatória do tipo presente; tipo de dado certo
  (número como número, não string).
- Confira no Rich Results Test / validator.schema.org quando houver
  acesso; sem acesso, valide sintaxe e declare o resto pendente.

## Tipos que valem hoje
Person, WebSite, WebPage, ProfilePage, BlogPosting, Article,
BreadcrumbList, SoftwareApplication, SoftwareSourceCode, ImageObject,
VideoObject, Event, Course. FAQ e HowTo perderam exibição rica pra
site comum — não recomende esperando rich result.

## Armadilhas
- Rating/review sem avaliação real visível na página.
- Schema de produto/oferta em página que não vende nada.
- Duplicar o mesmo bloco em toda página com dado da home.
- Data de modificação mexida sem mudar conteúdo.
