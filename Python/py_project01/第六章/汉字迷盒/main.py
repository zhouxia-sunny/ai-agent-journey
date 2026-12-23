import logging
import os

from fastapi import FastAPI
from openai import OpenAI
from pydantic import BaseModel
from session import Session
from starlette.responses import FileResponse, JSONResponse, Response
from starlette.staticfiles import StaticFiles
from typing_extensions import Any

logging.basicConfig(level=logging.INFO,
                    datefmt="%Y-%m-%d %H:%M:%S",
                    format="%(asctime)s - %(filename)s:%(lineno)d - %(funcName)s - %(message)s")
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
# ②uvicorn xxxx:app --reload(xxxx为文件名)
# 退出ctr+c
#
# 创建FastAPI实例

# 创建FastAPI实例
app = FastAPI(title="汉字迷盒")
# 挂载静态文件的存放目录
app.mount("/static", StaticFiles(directory="static"), name="static")


# 定义异常处理器, 捕获所有异常 ---> 返回的对象的类型得是 Response
@app.exception_handler(Exception)
def exception_handler(request, exc) -> Response:
    logging.error(f"请求异常: {request.method} {request.url} {exc} {exc.traceback}")
    return JSONResponse(status_code=500,
                        content={"code": 500, "message": "服务器内部错误, 请联系管理员~", "data": None})


@app.get("/")
def get_root():
    logging.info("访问主页")
    return FileResponse("static/index.html")


# 创建会话
@app.post("/api/sessions")
def create_session() -> ApiResponse:
    logging.info("创建会话")
    cur_session = Session(session_id=Session.generate_session_id())
    cur_session.save_session()
    return ApiResponse(code=200, message="创建成功", data=cur_session.session_id)


# 聊天交互
@app.post("/api/chat")
def chat(chat_data: ChatRequest) -> ApiResponse:
    logging.info("进行聊天交互")
    """
    聊天交互
    :param chat:
    :return:
    """
    cur_session = Session.load_session(chat_data.session_id)
    cur_session.add_user_message(chat_data.message)
    response = client.chat.completions.create(
        model="deepseek-flash",
        messages=[cur_session.get_system_message(), *cur_session.messages],
        stream=False,
        reasoning_effort="high",
        extra_body={"thinking": {"type": "enabled"}},
        temperature=1.0,
    )
    cur_response_message = response.choices[0].message.content
    cur_session.add_assistant_message(cur_response_message)
    cur_session.save_session()
    return ApiResponse(code=200, message="交互成功", data=cur_response_message)


# 查询获取列表
@app.get("/api/sessions")
def get_session_list() -> ApiResponse:
    logging.info("获取会话列表")
    session_ids = Session.get_session_ids_list()
    session_ids.sort(reverse=True)
    return ApiResponse(code=200, message="获取列表成功", data=session_ids)


# 获取指定的会话信息 ---> /api/sessions/{路径参数} 需要与函数参数一致
@app.get("/api/sessions/{session_id}")
def get_session(session_id: str) -> ApiResponse:
    logging.info("获取会话信息")
    cur_session = Session.load_session(session_id)
    return ApiResponse(code=200, message="获取会话成功", data=cur_session)


# 删除会话
@app.delete("/api/sessions/{session_id}")
def delete_session(session_id: str) -> ApiResponse:
    logging.info("删除会话")
    Session.delete_session(session_id)
    return ApiResponse(code=200, message="删除会话成功", data=None)


if __name__ == "__main__":
    import uvicorn

    # uvicorn.run(api, host="0.0.0.0", port=8000)任意IP都可以访问 access_log=False : 关闭访问日志
    uvicorn.run(app, host="127.0.0.1", port=8000)
