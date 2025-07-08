import os
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        MAX_CHARS = 10000

        directory_path = os.path.abspath(working_directory)
        dir_file_path = os.path.abspath(os.path.join(directory_path, file_path))

        if dir_file_path.startswith(directory_path) == False:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if os.path.isfile(dir_file_path) == False:
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(dir_file_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if os.path.getsize(dir_file_path) > 10000:
                file_content_string += f'\n[...File "{file_path} truncated at 10000 characters"]'

        return file_content_string



    except:
        raise Exception("Error: ")


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Return the content of the file as a string no larger than 10000 characters",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to a specific file",
            ),
        },
    ),
)
