import os
import argparse
from prompts import system_prompt
from dotenv import load_dotenv
from openai import OpenAI
from call_function import available_functions
from call_function import call_function
import sys


def main() -> None:
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY environment variable not set")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )
    parser = argparse.ArgumentParser(description="AI_Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true",
                        help="Enable verbose output")
    args = parser.parse_args()
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]
    for i in range(20):
        # call the model, handle responses, etc.
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages, tools=available_functions
        )
        if response.usage is None:
            raise RuntimeError("No value")
        else:
            prompt_tokens = response.usage.prompt_tokens
            response_tokens = response.usage.completion_tokens
        # safe to use some_value's attributes here
        message = response.choices[0].message
        messages.append(message)
        if message.tool_calls:
            for tool_call in message.tool_calls:
                result_message = call_function(tool_call, args.verbose)
                messages.append(result_message)
                if not result_message.get("content"):
                    raise Exception("Content is empty")
                if args.verbose:
                    print(f"-> {result_message['content']}")
        else:
            if args.verbose:
                print(f"User prompt: {args.user_prompt}")
                print(f"Prompt tokens: {prompt_tokens}")
                print(f"Response tokens: {response_tokens}")
                print("Response:")
                print(response.choices[0].message.content)

            else:
                print(response.choices[0].message.content)
            break
        if i == 19:
            print("Max number of iterations reached")
            exit(1)


if __name__ == "__main__":
    main()
