# Etapa 6 - Pitch

## O problema

Quem busca a primeira vaga júnior em TI recebe conselhos soltos e
contraditórios: o que estudar, como montar o currículo, o que colocar no
LinkedIn e no GitHub, como se preparar para a entrevista. Assistentes
genéricos respondem sobre qualquer assunto, mas podem inventar informações
e não mostram de onde tiraram a resposta.

## A solução

A **Lia** é uma assistente virtual de carreira em TI que responde apenas a
partir de uma base de conhecimento organizada, com 20 documentos práticos
sobre estudos, currículo, LinkedIn, portfólio, entrevistas e candidaturas.
Cada resposta cita a fonte e termina com um próximo passo concreto. Quando
a pergunta está fora do que ela sabe, ela diz isso claramente em vez de
inventar.

## Como funciona

A pergunta é buscada na base de conhecimento com pontuação transparente
por palavras-chave. O documento encontrado fundamenta a resposta, que pode
ser reescrita por um modelo de linguagem seguindo prompts que proíbem usar
informação fora do documento. É geração aumentada por recuperação (RAG) em
versão simples e explicável, adequada a um protótipo de portfólio.

## Valor demonstrado

- Problema real, ligado à jornada de quem está começando em TI.
- Respostas com fonte, próximo passo e recusa honesta fora do escopo.
- Avaliação medida: 20 de 20 perguntas do escopo recuperaram o documento
  certo e 5 de 5 perguntas fora do escopo foram recusadas corretamente,
  em um conjunto de 25 perguntas, com 9 testes automatizados passando.
- Código simples, sem dependências pesadas, fácil de explicar em
  entrevista e de evoluir: base maior, busca semântica e novos temas.
