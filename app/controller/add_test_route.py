from fastapi import FastAPI
from langchain.chat_models import init_chat_model
from langserve import add_routes

from app.utils.llm_utils import create_llm

def add_test_route(app: FastAPI):
  @app.get("/chat")
  async def chat():
    # model = init_chat_model(
    #     model="qwen/qwen3-4b",  # 模型名
    #     model_provider="openai",  # 必须填 openai（兼容协议）
    #     base_url="http://127.0.0.1:1234/v1",  # 自定义 API URL
    #     api_key="1234",  # 本地模型随便填
    #     temperature=0.7,
    # )
    # output = model.invoke("你好").content
    #
    # print(f"output:{output}")
    # return output
    # model_qwen = create_llm(platform_code='bailian-qwen-turbo')
    # model_qwen_output = model_qwen.invoke("你好，你是谁").content
    # print(f"model_qwen output: {model_qwen_output}")

    model_doubao = create_llm(platform_code='huoshan-doubao')
    model_doubao_output = model_doubao.invoke("你好，你是谁").content
    print(f"model_doubao output: {model_doubao_output}")

    return {
      # "model_qwen_output": model_qwen_output,
      "model_doubao_output": model_doubao_output
    }

  # Edit this to add the chain you want to add
  # add_routes(app, NotImp    # add_routes(app, NotImplemented)lemented)

  model = init_chat_model(
    model="doubao-seed-2-1-lite-260915",  # 模型名
    model_provider="openai",  # 必须填 openai（兼容协议）
    base_url="https://ark.cn-beijing.volces.com/api/v3/",  # 自定义 API URL
    api_key="ark-a391cb48-b5f6-4b24-8e13-0f398c7b6a0c-db694",  # 模型apikey
    temperature=0.7,
    streaming=False
  )

  # 测试专用
  import os
  import time
  import asyncio
  @app.get("/test")
  async def test():
    print(f"Process {os.getpid()} handling /test")
    return {"message": "Hello World"}

  @app.get("/sync_delay")
  async def sync_delay(delay: int = 1):
    """同步延迟delay秒"""
    print(f"Process {os.getpid()} handling /sync_delay")
    time.sleep(delay)
    return {"hello": "world"}

  @app.get("/async_delay")
  async def async_delay(delay: int = 1):
    """异步延迟delay秒"""
    print(f"Process {os.getpid()} handling /async_delay")
    await asyncio.sleep(delay)
    return {"hello": "world"}
# 测试专用

  add_routes(app=app, runnable=model, path="/doubao")
