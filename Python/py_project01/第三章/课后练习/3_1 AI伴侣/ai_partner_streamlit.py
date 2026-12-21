import streamlit as st
import os
from openai import OpenAI
from ai_partner_session import AiPartnerSession as aps

def load_sessions():
    list_session_ids=[]
    # 加载sessions目录下的文件
    if os.path.exists("sessions"):
        for file in os.listdir("sessions"):
            if file.endswith(".json"):
                list_session_ids.append(file[:-5])
    return list_session_ids

# 设置页面的配置项
st.set_page_config(
    page_title="AI 智能伴侣",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={},
)

st.title("AI 智能伴侣")
st.logo("../../resources/logo.png")
client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com",
)
list_session_ids=load_sessions()
list_session_ids.sort(reverse=True)
# try:
if "cur_session" not in st.session_state:
    cur_session = aps.load_session(list_session_ids[0])  if list_session_ids else aps()
    st.session_state.cur_session = cur_session
else:
    cur_session=st.session_state.cur_session
with st.sidebar:
    if st.button("新建会话", width="stretch", icon="✏️"):
        if cur_session.session_id!="":
            aps.save_session(cur_session)
            cur_session = aps()
            st.session_state.cur_session = cur_session
            st.rerun()

    for session_id in list_session_ids:
        col1, col2 = st.columns([4, 1])
        with col1:
            if st.button(session_id,icon="📑", key=session_id,type="tertiary" if session_id != cur_session.session_id else "primary"):
                cur_session = aps.load_session(session_id)
                st.session_state.cur_session = cur_session
                st.rerun()
        with col2:
            if st.button("❌", key="del"+session_id):
                if aps.del_session(session_id):
                    if cur_session.session_id==session_id:
                        st.session_state.pop("cur_session")
                    st.rerun()

    st.divider()
    nike_name=st.text_input("名字:", value=cur_session.partner_name,placeholder="请输入昵称...")
    if nike_name!=cur_session.partner_name:
        cur_session.partner_name=nike_name
        cur_session.save_session()
    personality=st.text_input("性格:", value=cur_session.partner_personality,placeholder="请输入性格...")
    if personality!=cur_session.partner_personality:
        cur_session.partner_personality=personality
        cur_session.save_session()
for message in cur_session.messages:
    st.chat_message(message["role"]).write(message["content"])

if user_prompt:=st.chat_input("请输入您的问题..."):
    st.chat_message("user").write(user_prompt)
    # 显示助手消息（流式）
    with st.chat_message("assistant"):
        # 直接传入生成器，Streamlit 会自动处理逐字显示
        full_message=st.write_stream(cur_session.generate_response(user_prompt, client))
        st.session_state.cur_session=cur_session
    cur_session.save_session()
# except Exception as e:
#     st.error(e)



