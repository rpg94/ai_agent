import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path):
    try:
        working_directory_path = os.path.abspath(working_directory)
        dir_file_path = os.path.abspath(os.path.join(working_directory_path, file_path))

        if dir_file_path.startswith(working_directory_path) == False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if os.path.exists(dir_file_path) == False:
            return f'Error: File "{file_path}" not found.'

        if file_path[-3:] != ".py":
            return f'Error: "{file_path}" is not a Python file.'


        result = subprocess.run(["python", dir_file_path], timeout=30, capture_output=True)

        output_text = f"STDOUT: {result.stdout.decode()} \n STDERR: {result.stderr.decode()}"

        if result.returncode != 0:
            output_text += f"\nProcess exited with code {str(result.returncode)}"

        return output_text

    except Exception as e:
        return f"Error: executing Python file: {str(e)}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="runs a python file",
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
