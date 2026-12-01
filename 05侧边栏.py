import streamlit as st
import os
from openai import OpenAI

st.set_page_config(
    page_title="温家正",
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
st.title("神开发的软件")
st.write("# 欢迎回来主人 我是你的老婆小燕燕 请尽情吩咐我")


#logo
st.image ("resources/cat.webp")

#系统提示词
system_prompt = """
                你叫%s，现在是用户的真实伴侣，请完全代入伴侣角色。
                :规则:
                1.每次只回1条消息
                2.禁止任何场景或状态描述性文字
                3.匹配用户的语言	I	
                4.回复简短,像微信聊天一样
                5.有需要的话可以用单等emoji表情
                6.用符合伴侣性格的方式对话
                7.回复的内容，要充分体现伴侣的性格特征
                伴侣性格:
                %s
                请严格遵守上述规则来回复用户。
            """

#初始化聊天信息 存储信息 在session_state中
if 'messages' not in st.session_state:
    st.session_state.messages = []
#名称
if 'nick_name' not in st.session_state:
    st.session_state.nick_name = "小燕燕"
#性格
if 'nature' not in st.session_state:
    st.session_state.nature = "活泼开朗的广东茂名姑娘"

#展示聊天记录
for message in st.session_state.messages:
    if message["role"] == "user":
        st.chat_message("user").write(message["content"])
    elif message["role"] == "assistant":
        st.chat_message("assistant").write(message["content"])



#创建与AI大模型交互的客户端
client = OpenAI(api_key=os.environ.get('DEEPSEEK_API_KEY'),base_url="https://api.deepseek.com")

#左侧边栏
# st.sidebar.subheader("伴侣信息")
# # #这样是在主页面
# # nick_name = st.text_input("伴侣名称")
# # 这样是在侧边栏 st.sidebar.text_input("伴侣名称")
# nick_name = st.sidebar.text_input("伴侣名称")

#左侧边栏 with 是streamlit中上下文管理器
with st.sidebar:
    st.subheader("伴侣信息")
    #名称输入框 input是文本框只有一行
    nick_name = st.text_input("伴侣名称", placeholder="请输入伴侣名称", value=st.session_state.nick_name)
    if nick_name:
        st.session_state.nick_name = nick_name

    #性格输入框 area是文本域
    nature = st.text_area("伴侣性格", placeholder="请输入伴侣性格", value=st.session_state.nature )
    if nature:
        st.session_state.nature = nature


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
            {"role": "system", "content": system_prompt % (st.session_state.nick_name, st.session_state.nature)},

            # 把之前存储在session_state中的消息添加到消息列表中 look
            *st.session_state.messages,
        ],

        #改为流式输出 下面的输出返回的结果也要改
        stream=True,
        reasoning_effort="high",
        extra_body={"thinking": {"type": "enabled"}}
    )

    # 输出返回的结果（这是非流式输出）
    # print("<---------大模型返回的结果:", response.choices[0].message.content)
    # st.chat_message("assistant").write(response.choices[0].message.content)


# ... existing code ...
    # 输出返回的结果（这是流式输出） st.empty()创建一个空的容器
    response_message = st.empty() # 创建一个空的容器

    # full_content = "" 是用来存储大模型返回的完整内容
    full_content = ""
    for chunk in response:
    #chunk.choices是列表，列表中包含一个字典，字典中包含一个delta键，delta键的值是一个字典，字典中包含一个content键，content键的值是字符串
        content = getattr(chunk.choices[0].delta, "content", "") or ""
        print("-------> 大模型返回的流式结果:", content)
        full_content += content
        response_message.write(full_content)


    # 保存大模型返回的结果
    st.session_state.messages.append({"role": "assistant", "content": full_content})
# ... existing code ...
