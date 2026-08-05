# Assistente de Voz com Inteligência Artificial

## Objetivo

Projeto desenvolvido para capturar a voz do usuário, converter em texto, enviar para a IA Gemini, receber uma resposta, converter essa resposta em áudio e reproduzi-la.

---

## Estrutura

```
assistente_voz/

├── app.py
├── config.py
├── utils.py
├── .env
├── requirements.txt
├── audio/
```

---

## Instalação

Crie um ambiente virtual:

```bash
python -m venv .venv
```

Ative:

Windows

```bash
.\.venv\Scripts\activate
```

Instale as dependências

```bash
pip install -r requirements.txt
```

---

## Configuração

No arquivo `.env` coloque sua chave:

```env
GEMINI_API_KEY=SUA_CHAVE
```

---

## Executar

```bash
python app.py
```

---

## Funcionalidades

- Captura voz pelo microfone
- Converte voz em texto
- Envia pergunta para o Gemini
- Recebe resposta
- Converte resposta em áudio
- Reproduz áudio
- Mantém histórico da conversa
- Encerra por comando de voz

Comando de encerramento:

```
encerrar assistente
```