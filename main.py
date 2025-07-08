import os
from dotenv import load_dotenv
from google import genai
import sys
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file
from functions.call_function import call_function


if len(sys.argv) < 2:
    print("Error: please provide a prompt")
    exit(1)


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

user_prompt = sys.argv[1]

system_prompt = """
You are a helpful AI coding agent.
You will reapeatedly perform function calls to get the required information and perform
any required tasks asked by the user.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_write_file,
        schema_run_python_file
    ]
)

messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
        ]


# iterate over this no more than 20 times or until response.text is returned
# while loop?
i = 0

try:
    while i < 20:
        i += 1
        response = client.models.generate_content(
                model='gemini-2.0-flash-001',
                contents=messages,
                config=types.GenerateContentConfig(
                        tools=[available_functions],
                        system_instruction=system_prompt
                        ),
                )


        if response.candidates:
            for candidate in response.candidates:
                if candidate.content:
                    # print(f"candidate.content: {candidate.content}")
                    # print(f"messages list: {messages}")
                    messages.append(candidate.content)

        if response.text and not response.function_calls:
            print(response.text)
            break

        if response.function_calls:
            function_call = response.function_calls[0]
            function_call_result = call_function(function_call)
            function_call_message = types.Content(
                parts=function_call_result.parts,
                role="tool"
            )
            messages.append(function_call_message)

            if function_call_result.parts:
                if not function_call_result.parts[0].function_response.response:
                    raise Exception("Error: no function response part")
                if len(sys.argv) > 2 and sys.argv[2] == '--verbose':
                    print(f"-> {function_call_result.parts[0].function_response.response}")



except Exception as e:
    raise Exception(f"Error: {e}")


# if len(sys.argv) > 2 and sys.argv[2] == '--verbose':
#     print(f"User prompt: {user_prompt}")
#     print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
#     print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
