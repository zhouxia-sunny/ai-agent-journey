from fastapi import FastAPI
# 启动命令
# ①fastapi dev "xxxx.py"(xxxx为文件名字)
# ②uiicron xxxx:app --reload(xxxx为文件名)
# 退出ctr+c
#
# 创建FastAPI实例
api=FastAPI()
@api.get("/")
def get_root():
    return {"message": "Hello World"}
@api.get("/item")
def get_item(item_id: int):
    return [{"item_id": 1, "num": 10},{"item_id": 2, "num": 20},{"item_id":3, "num": 40}]
if __name__ == "__main__":
    import uvicorn
    # uvicorn.run(api, host="0.0.0.0", port=8000)任意IP都可以访问
    uvicorn.run(api, host="127.0.0.1", port=8000)