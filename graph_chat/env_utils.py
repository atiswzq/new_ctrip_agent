import os
from pathlib import Path

from dotenv import load_dotenv

# override=True 确保.env文件优先
# 明确指定 .env 路径
load_dotenv(Path(__file__).parent.parent / '.env', override=True)

# 从环境变量读取配置
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_BASE_URL = os.getenv("DEEPSEEK_BASE_URL")

DASHSCOPE_API_KEY = os.getenv("DASHSCOPE_API_KEY")
DASHSCOPE_BASE_URL = os.getenv("DASHSCOPE_BASE_URL")
DASHSCOPE_EMD_API_KEY = os.getenv("DASHSCOPE_EMD_API_KEY")

ZHIPUAI_BASE_URL = os.getenv("ZHIPUAI_BASE_URL")
ZHIPUAI_API_KEY = os.getenv("ZHIPUAI_API_KEY")

DAYTONA_API_KEY = os.getenv("DAYTONA_API_KEY")
DAYTONA_BASE_URL = os.getenv("DAYTONA_BASE_URL")