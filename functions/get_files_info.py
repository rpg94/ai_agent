import os

"""
Added a bunch of test stuff in this directory and main, remove them once test suite is
implmemented in the root of the project.
"""

def get_files_info(working_directory, directory):
    try:
        directory_path = os.path.abspath(os.path.join(working_directory, directory))
        working_directory_path = os.path.abspath(working_directory)

        if directory_path.startswith(working_directory_path) == False:
            # why is this being called for get_files_info("calculator", ".")?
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

    
