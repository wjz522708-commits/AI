import streamlit as st
#设置页面的配置项
st.set_page_config(
    page_title="温家正",
    page_icon="🧊",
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
# 设置大标题
st.title('streamlit 入门演示')
# 设置一级标题
st.header('streamlit 一级标题')
#设置二级标题
st.subheader('streamlit 二级标题')

#段落文字
st.write('猫是一种深受人们喜爱的小型家养哺乳动物，性格灵动独立。')
st.write('猫天性爱干净，会经常舔舐毛发梳理身体。')

#图片
st.image('./resources/cat.webp',width=700)

# #音频
# st.audio('./resources/cat.mp4')
#
# #视频
# st.video('./resources/cat.mp4')

#表格
student_data = {
    "姓名":["王林","dbwudh","dwudguw","wjz"],
    "学号":["22222","767777","888888","0000000"]
}
st.table(student_data)

#输入框
name = st.text_input("请输入姓名")
st.write(f"您输入的姓名为：{name}")

#单选按钮
gender = st.radio("请输入你的性别",["男","女","未知"])
st.write(f"您性别为：{gender}")