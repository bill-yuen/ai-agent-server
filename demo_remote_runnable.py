from langchain_core.messages import HumanMessage
from langserve import RemoteRunnable

# def _run_demo_remote_runnable():
#   remote_llm = RemoteRunnable("http://127.0.0.1:7004/doubao/")
#   print(
#     remote_llm.invoke({"messages": [HumanMessage(content="你是谁，你可以做什么")]})
#   )
#
# _run_demo_remote_runnable()

# remote_llm = RemoteRunnable("http://127.0.0.1:7004/doubao/")
#
# for chunk in remote_llm.stream({"messages": [HumanMessage(content="你是谁，你可以做什么")]}):
#   print(chunk)

remote_llm = RemoteRunnable("http://127.0.0.1:7004/doubao/")

print(
  '\n\n--------------------------\n\n'.join([item.content for item in remote_llm.batch([
    {"messages": [HumanMessage(content="你是谁，你可以做什么")]},
    {"messages": [HumanMessage(content="翻译“一天一个样”为英语")]},
  ])])
)
