from langchain_community.embeddings import DashScopeEmbeddings
from langchain_openai import ChatOpenAI


from env_utils import DEEPSEEK_API_KEY, DEEPSEEK_BASE_URL, DASHSCOPE_EMD_API_KEY, DASHSCOPE_API_KEY, DASHSCOPE_BASE_URL

# openai的大模型
# llm = ChatOpenAI(
#     model='qwen3.7-plus',
#     temperature=0.6,
#     api_key=DASHSCOPE_API_KEY,
#     base_url=DASHSCOPE_BASE_URL,
# )

# 官方的deepseek
# llm = ChatOpenAI(
#     model='deepseek-v4-pro',
#     # model='deepseek-chat',
#     temperature=0.8,
#     api_key=DEEPSEEK_API_KEY,
#     base_url=DEEPSEEK_BASE_URL,
#     model_kwargs={
#         "extra_body": {"enable_thinking": False}  # 显式关闭思考模式
#     }
# )


# llm_for_graph = ChatOpenAI(
#       model='deepseek-v4-pro',
#       temperature=0.8,
#       api_key=DEEPSEEK_API_KEY,
#       base_url=DEEPSEEK_BASE_URL,
#       model_kwargs={
#         "extra_body": {"enable_thinking": False}  # 显式关闭思考模式
#       }
#   ).bind(response_format={"type": "json_object"})

# llm_for_graph2 = ChatOpenAI(
#         model="deepseek-v4-pro",  # deepseek-v4-pro 底层生成tokens就支持 json schema
#         api_key=DEEPSEEK_API_KEY,
#         base_url=DEEPSEEK_BASE_URL,
#         extra_body={
#             "enable_thinking": False   # 👈 设置为 True 开启，False 关闭
#         }
#     )

# deepseek_llm = init_chat_model(
#     model="deepseek-v4-pro",
#     model_provider="deepseek",
#     api_key=DEEPSEEK_API_KEY,
#     extra_body={
#         "thinking": {"type": "disabled"}  # 关闭思考模式
#     }
# )

# DASHSCOPE_API_KEY = "sk-2d1f5e51525a4d1d8452fc0da48c8fc7"
# DASHSCOPE_BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"
# multiModal_llm = llm = deepseek_llm2 = tongyi_llm = ChatOpenAI(
#     model="deepseek-v4-pro",  # deepseek-v4-pro 底层生成tokens就支持 json schema
#     api_key=DEEPSEEK_API_KEY,
#     base_url=DEEPSEEK_BASE_URL,
#     extra_body={
#         "enable_thinking": False  # 👈 设置为 True 开启，False 关闭
#     }
# )

llm = ChatOpenAI(
    model="deepseek-v4-pro",  # deepseek-v4-pro 底层生成tokens就支持 json schema
    api_key=DASHSCOPE_EMD_API_KEY,
    base_url=DASHSCOPE_BASE_URL,
    extra_body={
        "enable_thinking": False  # 👈 设置为 True 开启，False 关闭
    }
)

embedding = DashScopeEmbeddings(
    model="text-embedding-v3",
    dashscope_api_key=DASHSCOPE_EMD_API_KEY,
)

#  claude 的大模型调用
# llm = ChatOpenAI(
#     model='claude-3-7-sonnet-20250219',
#     temperature=0.8,
#     api_key=OPENAI_API_KEY,
#     base_url=OPENAI_BASE_URL,
# )



# 本地vllm 私有化部署的大模型: 采用--tool-call-parser == hermes
# 流式输出的时候，会有错误
# llm = ChatOpenAI(
#     model='qwen3-8b',
#     temperature=0.8,
#     api_key='xx',
#     base_url=LOCAL_BASE_URL,
#     extra_body={'chat_template_kwargs': {'enable_thinking': True}},
# )

# 本地sglang 本地私有化部署的大模型： 采用--tool-call-parser == qwen25
# llm = ChatOpenAI(
#     model='qwen3-8b',
#     temperature=0.8,
#     api_key='xx',
#     base_url='http://i-2.gpushare.com:42124/v1',
#     extra_body={'chat_template_kwargs': {'enable_thinking': True}},
# )

# llm = ChatOpenAI(
#     model='ds-qwen3-8b',
#     temperature=0.5,
#     api_key='',
#     base_url=LOCAL_BASE_URL,
#     # extra_body={'chat_template_kwargs': {'enable_thinking': True}},
# )

# multiModal_llm = ChatOpenAI(  # 多模态大模型
#     model='qwen-omni-3b',
#     api_key='xx',
#     base_url=LOCAL_BASE_URL,
# )


# llm = ChatOpenAI(
#     model='qwen-plus',
#     # model='qwen3-235b-a22b-thinking-2507',
#     temperature=0.6,
#     api_key=ALIBABA_API_KEY,
#     base_url=ALIBABA_BASE_URL,
#     # extra_body={'enable_thinking': True},
# )

# llm = ChatOpenAI(
#     model='kimi-k2-0711-preview',
#     temperature=0.6,
#     api_key=K2_API_KEY,
#     base_url=K2_BASE_URL,
#     # extra_body={'enable_thinking': True},
# )

# result = llm.invoke(input=[{"role": "user", "content": "今天，北京的天气怎么样？"}])
# print(result)