import streamlit as st
import os
from openai import OpenAI

st.set_page_config(
    page_title="AI智能伴侣",
    page_icon="💝",
    #控制布局
    layout="wide",
    #控制侧边栏
    initial_sidebar_state="expanded",
    menu_items={
        #可以在右上角跳转
        'Get Help': 'https://www.extremelycoolapp.com/help',
        'Report a bug': "https://www.extremelycoolapp.com/bug",
        'About': "# 这是一个神发明的程序"
    }
)
st.title("AI智能伴侣")
st.write("欢迎使用AI智能伴侣")
st.write("这是一个使用Streamlit开发的AI智能伴侣")

#logo
st.image ("resources/cat.webp")

#系统提示词
system_prompt = "You are a helpful assistant"

#初始化聊天信息 存储信息 在session_state中
if 'messages' not in st.session_state:
    st.session_state.messages = []

#展示聊天记录
for message in st.session_state.messages:
    if message["role"] == "user":
        st.chat_message("user").write(message["content"])
    elif message["role"] == "assistant":
        st.chat_message("assistant").write(message["content"])



#创建与AI大模型交互的客户端
client = OpenAI(api_key=os.environ.get('DEEPSEEK_API_KEY'),base_url="https://api.deepseek.com")

#消息输入框
prompt = st.chat_input("请输入你要问的问题")
if prompt:
    st.chat_message("user").write(prompt)
    print("-------> 调用AI大模型，提示词", prompt)
    # 添加用户消息到会话状态
    st.session_state.messages.append({"role": "user", "content": prompt})

    #调用AI大模型
    response = client.chat.completions.create(
        model="deepseek-v4-pro",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt},
        ],
        stream=False,
        reasoning_effort="high",
        extra_body={"thinking": {"type": "enabled"}}
    )
    # 输出返回的结果
    print("<---------大模型返回的结果:", response.choices[0].message.content)
    st.chat_message("assistant").write(response.choices[0].message.content)
    # 保存大模型返回的结果
    st.session_state.messages.append({"role": "assistant", "content": response.choices[0].message.content})


