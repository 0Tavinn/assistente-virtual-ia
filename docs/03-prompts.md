# Etapa 3 - Prompts do agente

Os prompts ficam em `src/prompts.py` e orientam o modelo de linguagem
quando a chave da API está configurada. Sem chave, o assistente responde
direto com o texto do documento recuperado, então o protótipo funciona nos
dois modos.

## Prompt de sistema

Define quem a Lia é, para quem ela responde e as regras obrigatórias:

1. Responder apenas com base no documento da base de conhecimento
   fornecido no contexto, sem conhecimento externo e sem inventar.
2. Se o contexto não responder, dizer que não tem informação suficiente e
   listar os temas cobertos.
3. Responder em português, de forma simples e acolhedora, em no máximo
   dois parágrafos curtos.
4. Terminar com um próximo passo prático.
5. Não prometer emprego, salário ou aprovação.
6. Não pedir dados pessoais sensíveis.

## Prompt de usuário

Entrega ao modelo o documento recuperado (título, categoria, conteúdo e
próximo passo) junto com a pergunta da pessoa, e pede a resposta seguindo
as regras do sistema usando somente aquele documento. É o padrão de
geração aumentada por recuperação (RAG) em versão simplificada: primeiro
busca, depois gera com fonte.

## Mensagens fixas

- **Boas-vindas:** apresenta a Lia, os temas que cobre e o compromisso de
  dizer quando não sabe.
- **Sem informação:** usada quando nenhum documento atinge o limiar de
  relevância; admite o limite e redireciona para os temas cobertos. Essa
  mensagem não depende do modelo, o que garante a recusa mesmo sem API.

## Por que assim

Separar busca e geração reduz respostas inventadas: o modelo nunca
responde "de memória", só reescreve um documento conhecido, e a fonte é
sempre exibida para a pessoa conferir.
