import anthropic
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=256,
    messages=[
        {
            "role": "user",
            "content": "Explain hash tables, "
            "collision resolution, load factors, resizing, and time complexity "
            "with examples."
        }
    ]
)

# print(response.content[0].text)
# print(response)
for block in response.content:
    if block.type == "text":
        print(block.text)
print("Input tokens:", response.usage.input_tokens)
print("Output tokens:", response.usage.output_tokens)
print("Stop reason:", response.stop_reason)
if response.stop_reason == "max_tokens":
    print("Warning: Response was truncated.")
