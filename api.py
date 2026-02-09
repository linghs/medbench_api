# openai==2.7.2
# requests==2.32.5
# httpx==0.28.1
import json
from openai import OpenAI

api_key = ""
base_url = "http://region-9.autodl.pro:19929/model"
path = "hmgptv3-agent"
question = "你好"

client = OpenAI(
    api_key=api_key,
    base_url=base_url,
)

completion = client.chat.completions.create(model=path, messages=[{'role': 'user', 'content': question}])
response = json.loads(completion.model_dump_json())
print(response['choices'][0]['message']['content'])
