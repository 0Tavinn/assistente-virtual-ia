# Etapa 4 - Aplicação funcional

O protótipo tem duas formas de conversar com a Lia, usando o mesmo núcleo
em `src/assistente.py`.

## Interface web (Streamlit)

```bash
pip install -r requirements.txt
streamlit run src/app.py
```

A tela mostra o objetivo do assistente, os temas cobertos e perguntas de
exemplo na barra lateral, e um chat em que cada resposta exibe a fonte da
base de conhecimento utilizada.

## Terminal (sem instalar nada)

```bash
python -m src.cli
python -m src.cli "Como monto meu currículo para vaga júnior?"
```

O modo terminal usa só a biblioteca padrão do Python, o que facilita testar
a busca e as respostas em qualquer máquina.

## Modo com modelo de linguagem (opcional)

Copie `.env.example` para `.env` e preencha `OPENROUTER_API_KEY`. Com a
chave, o modelo reescreve a resposta usando apenas o documento recuperado
e os prompts de `src/prompts.py`. Sem a chave, ou se a chamada falhar, a
resposta é o texto do próprio documento, com o próximo passo. O arquivo
`.env` está no `.gitignore` e nunca deve ser versionado; só o
`.env.example`, sem valores reais, faz parte do repositório.

## Arquitetura resumida

```text
Pergunta
  -> normalização (sem acentos, minúsculas, sem palavras vazias)
  -> busca pontuada na base de conhecimento (data/base_conhecimento.json)
  -> abaixo do limiar? admite que não sabe e redireciona
  -> documento encontrado: resposta com fonte e próximo passo
       (reescrita pelo modelo, se houver chave; senão, texto do documento)
```
