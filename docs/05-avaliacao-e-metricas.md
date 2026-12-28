# Etapa 5 - Avaliação e métricas

## Como foi avaliado

Foi criado um conjunto de **25 perguntas** em
`data/perguntas_avaliacao.json`: 20 dentro do escopo, uma para cada
documento da base, escritas com palavras diferentes das perguntas de
exemplo, e 5 fora do escopo (previsão do tempo, remédio, futebol, receita
e cotação do dólar), cuja resposta correta é admitir que não há
informação suficiente.

O script `src/avaliar.py` roda as perguntas sem chamar o modelo de
linguagem, medindo só a qualidade da busca:

```bash
python -m src.avaliar
```

## Métricas

- **Acurácia de recuperação:** nas perguntas do escopo, quantas vezes o
  documento recuperado é o esperado.
- **Recusa correta:** nas perguntas fora do escopo, quantas vezes o
  assistente admite o limite em vez de inventar.
- **Acurácia geral:** acertos sobre o total.

## Resultado obtido

```text
Avaliação da Lia (busca na base de conhecimento, sem modelo)
Perguntas no escopo: 20/20 (100%)
Recusas corretas fora do escopo: 5/5 (100%)
Acurácia geral: 100% em 25 perguntas
```

Além disso, os **9 testes automatizados** em `tests/test_assistente.py`
passam (`python -m unittest discover -s tests`), cobrindo integridade da
base, normalização de texto, respostas dentro e fora do escopo e a própria
avaliação.

## Leitura honesta do resultado

100% em 25 perguntas curadas mostra que a busca está consistente com a
base atual, mas não prova desempenho com perguntas reais e variadas de
usuários. Durante o desenvolvimento, a avaliação encontrou dois erros
reais que foram corrigidos: a palavra "remédio" casava com a palavra-chave
"dio" por substring (corrigido com fronteira de palavra) e "cronograma de
estudos" recuperava o documento errado (corrigido reforçando as
palavras-chave). Os próximos passos seriam ampliar o conjunto de
perguntas com formulações de usuários reais e, com uma base maior, trocar
a busca por palavras-chave por busca semântica com embeddings.
