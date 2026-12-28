# Etapa 2 - Base de conhecimento

A base fica em `data/base_conhecimento.json` e tem **20 documentos**
curados sobre carreira em TI para profissionais em início de carreira.

## Estrutura de cada documento

| Campo | Para que serve |
| --- | --- |
| `id` | Identificador único, usado na avaliação e na citação da fonte |
| `titulo` | Título exibido como fonte da resposta |
| `categoria` | Agrupamento temático mostrado na aplicação |
| `palavras_chave` | Termos e expressões que a busca usa para recuperar o documento |
| `pergunta_exemplo` | Pergunta típica que aquele documento responde |
| `resposta` | Conteúdo que fundamenta a resposta do assistente |
| `proximo_passo` | Ação prática sugerida ao final da resposta |

## Temas cobertos

Estudos e bootcamps, currículo de uma página, LinkedIn, GitHub e portfólio,
escolha de projeto, entrevista técnica, entrevista comportamental (método
STAR), organização de candidaturas, expectativas para o nível júnior,
Python para dados, SQL, Power BI, trilha full-stack, Git, inglês, formato
de trabalho (remoto, híbrido e presencial), pretensão salarial, IA
generativa e o funcionamento do próprio assistente.

## Critérios de curadoria

- Conteúdo prático e acionável, sem estatísticas inventadas nem promessas.
- Linguagem simples, pensando em quem está começando.
- Cada documento responde a uma dúvida específica e termina com um próximo
  passo concreto.
- Nada de dados pessoais: a base é genérica e reutilizável.

## Como a busca usa a base

A pergunta é normalizada (sem acentos, em minúsculas) e pontuada contra
cada documento: expressão-chave completa vale mais, seguida de palavras do
título, da pergunta de exemplo e do conteúdo. Se o melhor documento ficar
abaixo do limiar mínimo, o assistente admite que não tem informação
suficiente. Os detalhes estão em `src/assistente.py`.
