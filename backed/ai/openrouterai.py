from openai import OpenAI
from decouple import config
# openrouter api的调用
class Qwq:
    def __init__(self):
      self.client = OpenAI(
        base_url=config('OPENROUTER_AI_URL'),
        api_key=config('OPENROUTER_AI_KEY'),
      )
    def qwq_response(self, query):
      completion = self.client.chat.completions.create(
        extra_headers={
          "HTTP-Referer": "<YOUR_SITE_URL>", # Optional. Site URL for rankings on openrouter.ai.
          "X-Title": "<YOUR_SITE_NAME>", # Optional. Site title for rankings on openrouter.ai.
        },
        extra_body={},
        model="qwen/qwq-32b:free",
        messages=[
          {
            "role": "user",
            "content": query
          }
        ]
      )
      return completion.choices[0].message.content
    # for chunk in completion:
    #         delta = chunk.choices[0].delta
    #         if 'content' in delta:
    #             yield delta['content']