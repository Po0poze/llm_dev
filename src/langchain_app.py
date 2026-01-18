'''
langchain_LCELtes の ライブラリ確認
 1. Model I/O（モデル入出力） LLM による応答生成
    ・from langchain_ollama import ChatOllama
    ・from langchain_core.output_parsers import StrOutputParser
    
 2. Prompts（プロンプト管理） チャットボットの性格・指示
    ・from langchain._core.prompts import PromptTemplate 
 
 3. Chains（処理の流れをつなぐ） 処理の流れを構築

 4. Memory（会話メモリ） 会話の文脈保持

 5. Retrieval（検索・RAG） 外部知識検索
    
6. Agents（ツールを使うチャットボット） 自律的なタスク実行

'''

from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
#from langchain_core.prompts import PromptTemplate
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.chat_history import InMemoryChatMessageHistory


# MODEL
llm = ChatOllama(
    base_url="http://127.0.0.1:11434", 
    #model="llama2:7b"
    model="elyza-llama3-jp-8b"    
    )

#prompt = PromptTemplate.from_template("日本の{animal}について教えて")
prompt = ChatPromptTemplate.from_messages([
    ("system", "あなたは親切なアシスタントです。"),
    ("human", "{input}")
])

chain = prompt | llm | StrOutputParser()

store = {}

def get_history(session_id):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

chat = RunnableWithMessageHistory(
    chain,
    get_history,
    input_messages_key="input",
    history_messages_key="history"
)

def chat():
    pass

while True:
    user_input = input("あなた: ")
    if user_input in ["exit", "quit"]:
        break

    response = chat.invoke(
        {"input": user_input},
        config={"configurable": {"session_id": "user1"}}
    )
    print("AI:", response)


