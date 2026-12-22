A local AI agent built from scratch in Python. It talks to a model running on Ollama through the OpenAI-compatible API, so there is no paid key and no framework hiding the logic.

It remembers the conversation, saves every chat to disk so you can resume it later, follows a system prompt, streams its answers, and can use tools in several steps. It can also answer from your own documents (RAG): it searches a small knowledge base, answers only from what it finds, cites the source, and says so when the documents do not contain the answer.

