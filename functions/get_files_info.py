import os
from google import genai
from google.genai import types


def get_files_info(working_directory, directory):
    try:
        directory_path = os.path.abspath(os.path.join(working_directory, directory))
        working_directory_path = os.path.abspath(working_directory)

        if directory_path.startswith(working_directory_path) == False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        

        if os.path.isdir(directory_path) == False:
            return f'Error: "{directory}" is not a directory'
        
        file_info = []
        output_string = ""

        if directory == ".":
            output_string += "Result for current directory:\n"
        else:
            output_string += f"Result for '{directory}' directory:\n"

        for item in os.listdir(directory_path):
            item_path = os.path.join(directory_path, item)
            file_info.append(f"- {item}: file_size={os.path.getsize(item_path)}, is_dir={os.path.isdir(item_path)}\n")

        for info in file_info:
            output_string += info
        
        return output_string

    except:
        raise Exception(f"Error: problem with file or directory parsing")

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
    
