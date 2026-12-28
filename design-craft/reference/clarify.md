> **Contexto adicional necessário**: nível de conhecimento do público e estado emocional.

Reescreva textos de interface pouco claros para que os usuários entendam o que aconteceu, o que importa e o que fazer em seguida. Preserve o significado factual, a terminologia do produto e a voz da marca.

## Audite o texto

Leia o caminho de interação inteiro, não strings isoladas. Identifique:

- substantivos, verbos e ações ambíguos;
- jargão interno ou conhecimento presumido;
- rótulos, resultados e estados de sistema vagos;
- consequências, recuperação ou tempo ausentes;
- terminologia e capitalização inconsistentes;
- títulos, introduções, textos de ajuda e confirmações redundantes;
- texto que quebra em larguras realistas ou em tradução;
- tom que ignora estresse, risco, sucesso ou urgência.

Infira o público e a tarefa a partir do contexto do produto e da UI ao redor. Pergunte antes de alterar afirmações factuais, significado jurídico ou um termo que possa ser específico do domínio.

## Defina a hierarquia da mensagem

Para cada estado, decida:

1. o único fato de que o usuário precisa agora;
2. a ação disponível em seguida;
3. contexto de apoio que muda a decisão;
4. o tom adequado para este momento.

Diga cada ideia uma vez. Se o título já explica o estado, a introdução deve acrescentar informação nova ou desaparecer.

## Reescreva por função

### Ações e navegação

Use um verbo e um objeto específicos quando o resultado já não for óbvio. Rótulos devem descrever o que vai acontecer, não o gesto usado para disparar. Mantenha o mesmo substantivo e verbo para o mesmo conceito em todo o produto.

Para ações destrutivas, nomeie o objeto e a consequência. Prefira desfazer (undo) em vez de confirmação quando a recuperação for segura. Quando a confirmação for necessária, nomeie a ação tanto na mensagem quanto no botão em vez de usar `Sim`, `Não`, `OK` ou `Enviar` (`Yes`, `No`, `OK`, `Submit`).

### Formulários

Use rótulos persistentes; placeholders são exemplos, não rótulos. Coloque requisitos de formato e elegibilidade antes do envio. Explique por que uma informação é pedida apenas quando não for óbvio. O tratamento de campos obrigatórios e opcionais deve ser consistente.

A validação diz o que precisa de atenção e como corrigir sem culpar o usuário. Mantenha instruções relacionadas perto do campo e anuncie erros de forma acessível.

### Erros e permissões

Um erro acionável responde:

1. o que falhou;
2. por quê, quando for conhecido e útil;
3. como recuperar ou qual alternativa resta.

Não exponha códigos internos como mensagem principal. Não prometa uma causa ou resolução que o sistema não tem como saber. Trate privacidade, pagamento, exclusão, perda de acesso e trabalho bloqueado com seriedade; cordialidade é bem-vinda, piadas não.

### Estados de carregamento, vazio e sucesso

Texto de carregamento nomeia a operação real e cria uma expectativa honesta quando a espera é significativa. Mostre progresso determinado quando disponível; nunca invente progresso.

Um estado vazio distingue primeiro uso, sem resultados, filtros, permissões e falha. Explique o estado e ofereça a próxima ação útil.

Sucesso confirma o resultado concluído e menciona a próxima consequência apenas quando ela muda o que o usuário deve fazer. Sucesso rotineiro deve ser breve.

### Texto de ajuda e instrução

Texto de ajuda responde a uma pergunta implícita em vez de repetir o controle. Use divulgação progressiva para detalhes incomuns. Texto de link precisa fazer sentido fora de contexto; controles só com ícone precisam de nomes acessíveis.

## Voz, acessibilidade e localização

A voz permanece consistente; o tom se adapta ao momento. Use linguagem simples sem achatar terminologia que o público realmente domina.

- Escreva mensagens traduzíveis completas em vez de fragmentos concatenados.
- Mantenha variáveis e números estruturados para que tradutores possam reordená-los.
- Permita expansão em vez de abreviar antes da hora.
- Faça o texto alternativo transmitir a informação da imagem; use alt vazio para decoração.
- Mantenha nomes de leitor de tela alinhados com rótulos visíveis e resultados.
- Não dependa de pontuação, cor ou iconografia sozinhas para carregar a mensagem.

Mantenha um glossário curto de terminologia quando a inconsistência cruzar o produto. Não varie palavras por efeito literário numa interface.

## Verifique

Leia o fluxo em contexto e teste:

- compreensão sem conhecimento oculto do produto;
- acionabilidade em erros, estados vazios e pontos de decisão;
- precisão factual e terminologia consistente;
- escaneabilidade nas larguras alvo e com zoom de 200%;
- nomes longos, expansão de tradução, pluralização e valores dinâmicos;
- nomes acessíveis e mudanças de estado anunciadas;
- tom adequado à consequência e ao contexto emocional.

O texto final é o mais curto possível sem perder significado nem caminho de recuperação.

Quando a linguagem ler com limpeza, passe para `/design-craft polish` para a passada final.
