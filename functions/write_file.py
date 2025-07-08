import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        working_directory_path = os.path.abspath(working_directory)
        dir_file_path = os.path.abspath(os.path.join(working_directory_path, file_path))

        if dir_file_path.startswith(working_directory_path) == False:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.exists(os.path.dirname(dir_file_path)) == False:
            os.makedirs(dir_file_path)


        with open(dir_file_path, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except:
        raise Exception("Error: ")

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="writes content to a specified file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to a specific file",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to be writen to the file",
            ),
        },
    ),
)
