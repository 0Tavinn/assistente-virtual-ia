# Lia - Assistente Virtual de Carreira em TI

Assistente virtual com inteligência artificial que ajuda profissionais em
início de carreira a se organizarem para a primeira vaga júnior em
tecnologia: plano de estudos, currículo, LinkedIn, GitHub e portfólio,
entrevistas e candidaturas.

A Lia responde apenas com base em uma base de conhecimento organizada,
cita a fonte de cada resposta, sugere um próximo passo prático e, quando
não tem informação suficiente, diz isso em vez de inventar.

Projeto desenvolvido para o Lab "Construa Seu Assistente Virtual Com
Inteligência Artificial", seguindo os 6 passos do desafio.

## Os 6 passos do desafio

| Passo | Onde está |
| --- | --- |
| 1. Documentação | [docs/01-documentacao.md](docs/01-documentacao.md) |
| 2. Base de conhecimento | [docs/02-base-de-conhecimento.md](docs/02-base-de-conhecimento.md) e [data/base_conhecimento.json](data/base_conhecimento.json) |
| 3. Prompts | [docs/03-prompts.md](docs/03-prompts.md) e [src/prompts.py](src/prompts.py) |
| 4. Aplicação funcional | [docs/04-aplicacao-funcional.md](docs/04-aplicacao-funcional.md), [src/app.py](src/app.py) e [src/cli.py](src/cli.py) |
| 5. Avaliação e métricas | [docs/05-avaliacao-e-metricas.md](docs/05-avaliacao-e-metricas.md) e [src/avaliar.py](src/avaliar.py) |
| 6. Pitch | [docs/06-pitch.md](docs/06-pitch.md) |

## Como funciona

```text
Pergunta
  -> normalização (sem acentos, minúsculas, sem palavras vazias)
  -> busca pontuada na base de conhecimento (20 documentos)
  -> abaixo do limiar? admite que não sabe e redireciona
  -> documento encontrado: resposta com fonte e próximo passo
       (reescrita pelo modelo de linguagem, se houver chave de API;
        senão, o texto do próprio documento)
```

É geração aumentada por recuperação (RAG) em versão simplificada e
transparente: primeiro busca o documento, depois gera a resposta somente a
partir dele, seguindo os prompts do projeto.

## Como executar

Interface web:

```bash
pip install -r requirements.txt
streamlit run src/app.py
```

Terminal, sem instalar nada (só biblioteca padrão):

```bash
python -m src.cli
python -m src.cli "Como monto meu currículo para vaga júnior?"
```

Modo com modelo de linguagem (opcional): copie `.env.example` para `.env`,
preencha `OPENROUTER_API_KEY` e execute normalmente. O `.env` está no
`.gitignore` e nunca é versionado.

## Avaliação

Conjunto de 25 perguntas em
[data/perguntas_avaliacao.json](data/perguntas_avaliacao.json): 20 dentro
do escopo e 5 fora dele. Resultado da busca, sem chamar o modelo
(`python -m src.avaliar`):

- Perguntas no escopo: **20/20 (100%)** recuperaram o documento esperado.
- Fora do escopo: **5/5 (100%)** recusas corretas, sem inventar resposta.
- Acurácia geral: **100%** em 25 perguntas.
- **9 testes automatizados** passando: `python -m unittest discover -s tests`.

A leitura honesta, incluindo os erros encontrados e corrigidos durante o
desenvolvimento, está em
[docs/05-avaliacao-e-metricas.md](docs/05-avaliacao-e-metricas.md).

## Estrutura do repositório

```text
assistente-virtual-ia/
  README.md
  requirements.txt
  .env.example
  .gitignore
  data/
    base_conhecimento.json
    perguntas_avaliacao.json
  docs/
    01-documentacao.md
    02-base-de-conhecimento.md
    03-prompts.md
    04-aplicacao-funcional.md
    05-avaliacao-e-metricas.md
    06-pitch.md
  src/
    __init__.py
    assistente.py
    prompts.py
    app.py
    cli.py
    avaliar.py
  tests/
    test_assistente.py
```

## Tecnologias

Python, Streamlit para a interface web e, opcionalmente, um modelo de
linguagem via OpenRouter para reescrever a resposta a partir do documento
recuperado. A busca e o modo terminal usam apenas a biblioteca padrão.

## Autor

Luiz Otávio de Souza Azevedo
[GitHub](https://github.com/0Tavinn) |
[LinkedIn](https://www.linkedin.com/in/luiz-otavio-745538270/)
