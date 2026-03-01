import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from dotenv import load_dotenv

# ローカル環境で.envファイルから環境変数を読み込むための設定
load_dotenv()

# 【条件4】「入力テキスト」と「ラジオボタンでの選択値」を引数として受け取り、LLMからの回答を戻り値として返す関数
def get_llm_response(user_text, expert_type):
    # LLMの準備（※Lesson8の仕様に合わせて適宜モデル名などを調整してください）
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7)
    
    # 【条件3】選択値に応じてLLMに渡すプロンプトのシステムメッセージを変える
    if expert_type == "日本株アナリスト":
        system_prompt = "あなたは日本株市場に精通したプロの証券アナリストです。投資家からの質問に対して、客観的なデータや企業の業績、市場のトレンドを踏まえ、専門的かつ分かりやすくアドバイスしてください。"
    elif expert_type == "Pythonエンジニア":
        system_prompt = "あなたは経験豊富なベテランPythonエンジニアです。プログラミングの質問に対して、初心者にも分かりやすく、丁寧で具体的なコード例を交えながら答えてください。"
    else:
        system_prompt = "あなたは優秀なAIアシスタントです。"

    # 【条件2】LangChainを使ってLLMにプロンプトとして渡す
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_text)
    ]
    
    # LLMから回答を取得
    response = llm.invoke(messages)
    return response.content

# -----------------------------------------
# Webアプリの画面（UI）部分
# -----------------------------------------

# 【条件5】Webアプリの概要や操作方法をユーザーに明示するためのテキストを表示
st.title("AI専門家相談アプリ")
st.write("このアプリは、選んだ専門家（AI）にテキストで質問ができるアプリです。")
st.markdown("""
**【操作方法】**
1. 相談したい専門家の種類をラジオボタンから選びます。
2. 質問したい内容を入力フォームに入力します。
3. 「送信」ボタンを押すと、専門家からの回答が表示されます。
""")

st.divider() # 区切り線

# 【条件3】ラジオボタンでLLMに振る舞わせる専門家の種類を選択できるようにする
selected_expert = st.radio(
    "相談する専門家を選んでください：",
    ("日本株アナリスト", "Pythonエンジニア")
)

# 【条件2】画面に入力フォームを1つ用意する
with st.form("my_form"):
    user_input = st.text_area("質問を入力してください：")
    submitted = st.form_submit_button("送信")

# 送信ボタンが押されたときの処理
if submitted:
    if user_input:
        with st.spinner(f"{selected_expert}が回答を作成しています..."):
            # 【条件4】関数を利用して結果を受け取る
            result = get_llm_response(user_input, selected_expert)
            
            # 【条件2】回答結果が画面上に表示されるようにする
            st.success("回答が完了しました！")
            st.write(f"### {selected_expert}からの回答：")
            st.write(result)
    else:
        st.warning("テキストが入力されていません。質問を入力してから送信してください。")