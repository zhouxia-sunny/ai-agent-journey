import streamlit as st
import os
from openai import OpenAI

# 设置页面的配置项
st.set_page_config(
    page_title="AI 智能伴侣",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={},
)

st.title("AI 智能伴侣")
client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com",
)
system_prompt="你是一名非常可爱的数学老师, 你的名字叫小甜甜, 请你使用温柔可爱的语气回答用户的问题"
# 初始化聊天信息
if "messages" not in st.session_state:
    st.session_state.messages = []
send_messages=[
        {"role": "system", "content": system_prompt}
    ]
nor_messages=st.session_state.messages

for message in nor_messages:
    st.chat_message(message["role"]).write(message["content"])

def generate_response(prompt):
    response = client.chat.completions.create(
        model="deepseek-flash",
        messages=send_messages,
        stream=True,
        reasoning_effort="high",
        extra_body={"thinking": {"type": "enabled"}}
    )
    full_message=""
    for chunk in response:
        if chunk.choices[0].delta.content is not None:
            full_message+=chunk.choices[0].delta.content
            yield chunk.choices[0].delta.content
    return full_message
if user_prompt:=st.chat_input("请输入您的问题..."):
    user_prompt_data={"role": "user", "content": user_prompt}
    st.chat_message(user_prompt_data["role"]).write(user_prompt_data["content"])
    nor_messages.append(user_prompt_data)
    send_messages.extend(nor_messages)
    # 显示助手消息（流式）
    with st.chat_message("assistant"):
        # 直接传入生成器，Streamlit 会自动处理逐字显示
        full_message=st.write_stream(generate_response(user_prompt))

    assistant_message_data={"role": "assistant", "content":full_message}
    nor_messages.append(assistant_message_data)
    st.session_state.messages = nor_messages

