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

# ===== AI批改 2026-12-17（D14 课后练习·AI伴侣聊天）=====
# 【结论】通过，无 bug。这是把视频1的 streamlit + LLM API 串起来的完整小应用：
#   set_page_config、OpenAI 兼容客户端(DeepSeek)、system_prompt、
#   st.session_state.messages 存历史、遍历渲染气泡、chat_input 收消息、
#   write_stream 流式输出——链路完整，是 D16「流式输出与会话管理」的提前预热，做得好。
# 【核对结论（都正确，勿改）】
#   1) model="deepseek-flash" 是当前有效模型名（DeepSeek V4.1 Flash，2026-09 上线）；
#      reasoning_effort="high" + extra_body={"thinking":{"type":"enabled"}} 是官方思考模式写法；
#   2) 用 st.chat_input 而非 text_input+form，聊天场景正确选择；
#   3) `for chunk ... if delta.content is not None` 处理流式增量，写法标准。
# 【可选优化（非错误，属 D16/D21 进阶点，明天再练）】
#   1) 潜在重复发送风险：`send_messages` 是全局列表，每次用户发言都
#      `send_messages.extend(nor_messages)`，而 nor_messages 已含本轮 user，且历史会越滚越长；
#      更稳的做法是每轮现构 `messages=[system] + st.session_state.messages`，避免累积。
#   2) 对话历史无裁剪，长聊会 token 膨胀——D16/D21 会讲裁剪策略，到时回头优化。
#   3) 异常处理：client 调用建议包 try/except，API 失败时 st.error 提示，别让应用白屏。
# 【昨日/本次错题联动】本次无错题；本文件的流式输出正好对应次日自测题考点，留意 chunk 增量拼接。

