import anthropic
import json
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic()


def get_course_info(course_code):
    # TODO: Reuse your existing implementation.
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


def get_student_gpa(student_name):
    # TODO: Implement a mock GPA lookup.
    students = {
        "Alice": {"gpa": 3.8},
        "Bob": {"gpa": 3.6},
        "Charlie": {"gpa": 3.9}
    }

    return students.get(
        student_name,
        {"error": "Student not found"}
    )


def get_course_schedule(course_code):
    # TODO: Implement a mock schedule lookup.
    schedules = {
        "CS61B": {
            "days": "Monday and Wednesday",
            "time": "10 AM"
        },
        "CS170": {
            "days": "Tuesday and Thursday",
            "time": "2 PM"
        },
        "DATA140": {
            "days": "Monday and Wednesday",
            "time": "1 PM"
        }
    }

    return schedules.get(
        course_code,
        {"error": "Course not found"}
    )


tools = [
    # TODO: Define all three tool schemas.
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
    },
    {
        "name": "get_student_gpa",
        "description": (
            "Retreive student gpa from the application's mock gpa database."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "student_name": {
                    "type":"string",
                    "description": "student_name, such as Alice"
                }
            },
            "required": ["student_name"],
            "additionalProperties": False
        }
    },
    {
        "name": "get_course_schedule",
        "description": (
            "Retrieve course schedule which is days and time "
            "from the application's mock course database."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "course_code": {
                    "type": "string",
                    "description": "Course code, such as DATA140"
                }
            },
            "required": ["course_code"],
            "additionalProperties": False
        }
    }
]


def execute_tool(name, arguments):
    # TODO: Validate tool name and arguments.
    # TODO: Execute the requested function.
    # TODO: Return the result.
    if name == "get_course_info":
        course_code = arguments.get("course_code")

        if isinstance(course_code, str):
            return get_course_info(course_code)

        return {"error": "Invalid course code"}

    # TODO: Implement the other two tools.
    elif name == "get_student_gpa":
        student_name = arguments.get("student_name")

        if isinstance(student_name, str):
            return get_student_gpa(student_name)

        return {"error": "Invalid student name"}
    
    elif name == "get_course_schedule":
        course_code = arguments.get("course_code")

        if isinstance(course_code, str):
            return get_course_schedule(course_code)

        return {"error": "Invalid course code"}


    return {"error": "Unknown tool"}


def ask_assistant(question):
    # TODO: Construct the initial messages.
    messages = [
        {
            "role": "user",
            "content": question
        }
    ]
    # TODO: Send the first API request.
    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=2048,
        tools=tools,
        messages=messages
    )
    # TODO: Inspect response content blocks.
    tool_results = []

    if response.stop_reason == "tool_use":
        for block in response.content:
            if block.type != "tool_use":
                continue
            
            print("Tool selected:", block.name)
            print("Arguments:", block.input)

            result = execute_tool(block.name, block.input)

            print("Tool result:", result)

            tool_results.append({
                "type": "tool_result",
                "tool_use_id": block.id,
                "content": json.dumps(result),
                "is_error": "error" in result
            })

    # TODO: Execute requested tools.
    # TODO: Append tool results to messages.
    # TODO: Send the follow-up API request.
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
    # TODO: Return the final response.
    else:
        for block in response.content:
            if block.type == "text":
                print(block.text)



def main():
    # TODO: Implement the interactive input loop.
    print("Welcome to Course AI Assistant!")

    while True:
        user_input = input("What do you want to lookup? ")

        if user_input == "":
            continue
            
        if user_input == "exit":
            print("Goodbye!")
            break
        
        ask_assistant(user_input)




if __name__ == "__main__":
    main()
