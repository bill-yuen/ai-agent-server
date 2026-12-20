from app.controller.add_custom_stream_route import add_custom_stream_route
from app.controller.add_docs_route import add_docs_route
from app.controller.add_graph_proxy_route import add_graph_proxy_route
from app.controller.add_test_route import add_test_route
from app.controller.add_complex_search_route import add_complex_search_route
from app.model.LlmDemoModel import add_llm_demo_route
from app.controller.add_file_route import add_file_route
from app.utils.next_id import add_next_id_route

# /*@formatter:off*/
routes = [
  add_docs_route,               # 代理文档静态资源
  add_test_route,               # 测试接口
  add_graph_proxy_route,        # 代理自定义工作流
  add_custom_stream_route,      # 自定义流式接口
  add_llm_demo_route,
  add_complex_search_route,
  add_next_id_route,
  add_file_route,
]
# /*@formatter:on*/
