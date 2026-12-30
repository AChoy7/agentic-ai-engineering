import anthropic
from dotenv import load_dotenv
from pydantic import BaseModel, ValidationError
from typing import Literal

load_dotenv()

client = anthropic.Anthropic()


class FeaturePlan(BaseModel):
    # TODO: Define the required fields.
    feature: str
    priority: Literal["low","medium","high"]
    components: list[str]
    tasks: list[str]
    acceptance_criteria: list[str]


def generate_plan(requirement):
    # TODO: Request structured output from Claude.
    response = client.messages.parse(
        model="claude-haiku-5-5",
        max_tokens=2048,
        system="Extract a structured implementation plan from the user's description of the software.",
        messages=[
            {
                "role": "user",
                "content": (
                    requirement
                )
            }         
        ],
        output_format=FeaturePlan
    )

    # TODO: Return the response.
    return response



def main():
    print("Welcome to AI Feature Planner!")

    # TODO: Create your input loop.
    while True:
        
    # TODO: Handle empty input and exit.
        user_input = input("Enter your software requirement: ")
        if user_input == "":
            continue
            
        if user_input == "exit":
            print("Goodbye!")
            break
    # TODO: Generate the feature plan.
        response = generate_plan(user_input)
    # TODO: Check for incomplete or invalid responses.
        if response.stop_reason == "max_tokens" or response is None:
            print("Could not obtain a complete structured response.")
            continue
    # TODO: Print the structured output.
        else:
            print(response.parsed_output.model_dump())
        
    # TODO: Display token usage.
        print("Input tokens:", response.usage.input_tokens)
        print("Output tokens:", response.usage.output_tokens)
        print("Stop reason:", response.stop_reason)

if __name__ == "__main__":
    main()
