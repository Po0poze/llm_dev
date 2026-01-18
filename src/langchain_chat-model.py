from langchain_community.chat_models import ChatOllama
from langchain_core.messages import (
    AIMessage,
    HumanMessage,
    SystemMessage,
)

chat = ChatOllama(
    model="elyza-llama3-jp-8b",
    base_url="http://localhost:11434"
)

# メッセージを定義（SystemMessage、AIMessageを含む）
messages = [
    SystemMessage(content="あなたは親しみやすいAIアシスタントです。"),
    HumanMessage(content="こんにちは、自己紹介をお願いします。"),
    AIMessage(content="こんにちは！私はあなたをサポートするAIアシスタントです。何でも質問してください！"),
    HumanMessage(content="あなたの設計目的を教えてください。")
]

response = chat.invoke(messages)
print(response.content)