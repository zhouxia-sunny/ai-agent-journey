# Streamlit是一个开源的Python库，专为数据工程师及机器学习工程师设计，用来快速基于Python代码构建交互式的web网站（无需掌握前端技术）。
# 官方网站： https://streamlit.io
# 安装streamlit：pip install streamlit
# 运行程序：streamlit run xxxx.py
import streamlit as st
# 设置页面的配置项
st.set_page_config(
    page_title="Streamlit入门",
    page_icon="🧊",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={},
)
# 大标题
st.title("Streamlit 入门演示")
st.header("一级标题")
st.subheader("二级标题")

# 段落文字
st.write("布偶猫，被誉为“猫中仙女”，以其优雅的外表和温顺的性格成为最受欢迎的宠物猫之一。")
st.write("它们体型较大，成年后可达10-20斤，拥有深邃的蓝色眼眸和柔顺的中长毛，毛色多为双色、手套色或重点色，宛如戴着一副可爱的面具。最迷人的是其松弛柔软的体态，当你抱起它时，它会像布偶一样全身放松，信赖地偎依在主人怀中，“布偶”之名便由此而来。")
st.write("性格是布偶猫最大的魅力。它们极度温顺、安静且粘人，被称为“小狗猫”，喜欢跟随主人走动，享受陪伴。它们通常脾气极好，忍耐力强，能与儿童和其他宠物友好相处，是理想的家庭伴侣。其轻柔的叫声和爱撒娇的天性，能带给主人无尽的温暖与治愈。")
st.write("养护方面，需要定期梳理其丰厚毛发以防止打结，并提供足够的关注与互动。拥有一只布偶猫，就如同拥有了一位温柔优雅、终生依恋的毛茸茸家人。")

# 图片
# st.image("./resources/cat.jpg")
st.image("resources/cat.jpg")

# 音频
st.audio("resources/news.mp3")

# 视频
st.video("resources/news.mp4")

# Logo
st.logo("resources/logo.png")

# 表格
student_data = {

    "姓名": ["王林", "李慕婉", "贝罗", "莫厉海", "石萧"],
    "学号": ["20260001", "20260002", "20260003", "20260004", "20260005"],
    "语文": [98, 90, 59, 29, 80],
    "数学": [88, 78, 65, 70, 39],
    "英语": [99, 89, 87, 59, 62],
    "总分": [285, 257, 211, 158, 181]
}
st.table(student_data)

# 输入框
# 普通输入框
name = st.text_input("请输入姓名")
st.write(f"您输入的姓名为: {name}")

# 密码输入框
password = st.text_input("请输入密码", type="password")
st.write(f"您输入的密码为: {password}")

# 单选按钮
gender = st.radio("请输入您的性别", ["男", "女", "未知"], index=2)
st.write(f"您的性别为: {gender}")
if "push_count" not in st.session_state:
    st.session_state.push_count = 0
def on_button_click():
    st.session_state.push_count +=1
    st.rerun()
st.button("提交一次",on_click=on_button_click);
st.write(f"提交次数:{st.session_state.push_count}")

# ===== AI批改 2026-12-17（D14 课后练习·streamlit入门）=====
# 【结论】通过，无 bug。组件用法全部正确：set_page_config 置于最前；
#   title/header/subheader、write 文本、image/audio/video/logo 相对路径、
#   table 字典数据、text_input/radio、以及 session_state 计数器+on_click 回调都对。
# 【计数器写法点评】用 `if "push_count" not in st.session_state` 初始化防 KeyError，
#   回调里 `+=1` 后 st.rerun() 触发整段重跑——正好印证今天自测题 Q1 的 rerun 机制，学以致用。
# 【可选优化（非错误）】
#   1) `st.button(...);` 行尾分号可去掉（Python 不需要）；
#   2) 回调里已有状态变更，Streamlit 会自动 rerun，这里的 st.rerun() 可省略；
#   3) 密码框 st.text_input(type="password") 只做演示，真实场景切勿 write 打印明文密码。
# 【昨日/本次错题联动】本次无错题；今日自测 Q1/Q2 的 rerun 机制请用本文件计数器加深理解。
