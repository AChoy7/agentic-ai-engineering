import anthropic
import json
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic()


def get_course_info(course_code):
    courses = {
        "CS61B": {
            "name": "Data Structures",
            "units": 4,
            "available_seats": 17
        },
        "CS170": {
            "name": "Algorithms",
            "units": 4,
            "available_seats": 8
        },
        "DATA140": {
            "name": "Probability for Data Science",
            "units": 4,
            "available_seats": 3
        }
    }

    return courses.get(
        course_code,
        {"error": "Course not found"}
    )

tools = [
    {
        "name": "get_course_info",
        "description": (
            "Retrieve course name, units, and available seats "
            "from the application's mock course database."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "course_code": {
                    "type": "string",
                    "description": "Course code, such as CS170"
                }
            },
            "required": ["course_code"],
            "additionalProperties": False
        }
    }
]

messages = [
    {
        "role": "user",
        "content": "How many seats are available in CS999?"
    }
]

response = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=2048,
    tools=tools,
    messages=messages
)

print(response.content)
print("Stop reason:", response.stop_reason)


tool_results = []

if response.stop_reason == "tool_use":
    for block in response.content:
        if block.type != "tool_use":
            continue

        print("Requested tool:", block.name)
        print("Arguments:", block.input)

        if block.name == "get_course_info":
            course_code = block.input.get("course_code")

            if isinstance(course_code, str):
                result = get_course_info(course_code)
            else:
                result = {"error": "Invalid course code"}
        else:
            result = {"error": "Unknown tool"}

        tool_results.append({
            "type": "tool_result",
            "tool_use_id": block.id,
            "content": json.dumps(result),
            "is_error": "error" in result
        })

    print(tool_results)
    
    if response.stop_reason == "tool_use":
        messages.append({
            "role": "assistant",
            "content": response.content
        })

        messages.append({
            "role": "user",
            "content": tool_results
        })

        final_response = client.messages.create(
            model="claude-haiku-5-5",
            max_tokens=2048,
            tools=tools,
            messages=messages
        )

        for block in final_response.content:
            if block.type == "text":
                print(block.text)

        print("Stop reason:", final_response.stop_reason)

    else:
        for block in response.content:
            if block.type == "text":
                print(block.text)

# print(get_course_info("CS170"))