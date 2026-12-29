import anthropic
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic()

def ask_model(question):
    # TODO: Send an API request to Claude.
    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=1024,
        # can add a system prompt to specialize the LLM behavior, responsibility, and response
        system="You are a computer science tutor. Explain concepts intuitively using examples. Politely redirect questions unrelated to computer science",
        messages=[
            {
                "role":"user",
                "content": question
            }
        ]
    )
    
    # TODO: Return the response object.
    return response


def main():
    print("Welcome to CS Tutor!")
    
    # TODO: Create a continuous input loop.
    while True:

        # take in user input
        user_input = input("Ask any CS question or type 'exit' to exit: ").strip()

    # TODO: Handle the exit condition.
        if user_input == "exit":
            print("Goodbye!")
            break

    # TODO: Reject empty questions.
        if user_input == "":
            continue

    # TODO: Call ask_model().
        response = ask_model(user_input)

    # TODO: Print the generated response.
        for block in response.content:
            if block.type == "text":
                print(block.text)

    # TODO: Print input and output token usage.
        print()
        print("Input tokens:", response.usage.input_tokens)
        print("Output tokens:", response.usage.output_tokens)
        print("Stop reason:", response.stop_reason)
        if response.stop_reason == "max_tokens":
            print("Warning: Response was truncated.")
        print()


if __name__ == "__main__":
    main()
