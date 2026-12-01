# Please install OpenAI SDK first: `pip3 install openai`
import os
from openai import OpenAI

# API Key 从环境变量读取，不要写死在代码里（避免上传 GitHub 后泄露）
api_key = os.getenv("DASHSCOPE_API_KEY")
if not api_key:
    raise SystemExit(
        "未找到环境变量 DASHSCOPE_API_KEY。\n"
        "Windows 临时设置：set DASHSCOPE_API_KEY=sk-xxx 后再运行\n"
        "或在 PyCharm 的 Run/Debug Configurations -> Environment variables 里配置"
    )

client = OpenAI(
    api_key=api_key,
    base_url="https://ws-wavi1itp3f9ny1vl.cn-beijing.maas.aliyuncs.com/compatible-mode/v1",
)

messages = [{"role": "user", "content": "你是谁"}]
completion = client.chat.completions.create(
    model="qwen3.8-max",  # 您可以按需更换为其它深度思考模型
    messages=messages,
    extra_body={"enable_thinking": True},
    stream=True
)
is_answering = False  # 是否进入回复阶段
print("\n" + "=" * 20 + "思考过程" + "=" * 20)
for chunk in completion:
    if not chunk.choices:
        continue
    delta = chunk.choices[0].delta
    if hasattr(delta, "reasoning_content") and delta.reasoning_content is not None:
        if not is_answering:
            print(delta.reasoning_content, end="", flush=True)
    if hasattr(delta, "content") and delta.content:
        if not is_answering:
            print("\n" + "=" * 20 + "完整回复" + "=" * 20)
            is_answering = True
        print(delta.content, end="", flush=True)
