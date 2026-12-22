import os
from fastapi import FastAPI
from openai import OpenAI
from pydantic import BaseModel
from starlette.responses import FileResponse
from starlette.staticfiles import StaticFiles
from typing_extensions import Any
from session import Session

client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com",
)
# 数据模型
class ApiResponse(BaseModel):
    code: int
    message: str
    data: Any  # 任意类型的数据
class ChatRequest(BaseModel):
    session_id: str
    message: str
# 启动命令
# ①fastapi dev "xxxx.py"(xxxx为文件名字)
# ②uiicron xxxx:app --reload(xxxx为文件名)
# 退出ctr+c
#
# 创建FastAPI实例

# 创建FastAPI实例
app=FastAPI(title="汉字迷盒")
# 挂载静态文件的存放目录
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def get_root():
    return FileResponse("static/index.html")
@app.post("/api/sessions")
def creat_session()->ApiResponse:
    cur_session=Session(session_id=Session.generate_session_id())
    cur_session.save_session()
    return ApiResponse(code=200,message="创建成功",data=cur_session.session_id)
@app.post("/api/chat")
def chat(chat_data:ChatRequest) -> ApiResponse:
    """
    聊天交互
    :param chat:
    :return:
    """
    cur_session=Session.load_session(chat_data.session_id)
    cur_session.add_user_message(chat_data.message)
    response = client.chat.completions.create(
        model="deepseek-flash",
        messages=[cur_session.get_system_message(),*cur_session.messages],
        stream=False,
        reasoning_effort="high",
        extra_body={"thinking": {"type": "enabled"}},
        temperture=1.0,
    )
    cur_response_message=response.choices[0].message.content
    cur_session.add_assistant_message(cur_response_message)
    cur_session.save_session()
    return ApiResponse(code=200,message="交互成功",data=cur_response_message)



if __name__ == "__main__":
    import uvicorn
    # uvicorn.run(api, host="0.0.0.0", port=8000)任意IP都可以访问
    uvicorn.run(app, host="127.0.0.1", port=8000)