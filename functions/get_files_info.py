import os

"""
Added a bunch of test stuff in this directory and main, remove them once test suite is
implmemented in the root of the project.
"""

def get_files_info(working_directory, directory):
    directory_path = os.path.abspath(os.path.join(working_directory, directory))
    working_directory_path = os.path.abspath(working_directory)

    if directory_path.startswith(working_directory_path) == False:
        # why is this being called for get_files_info("calculator", ".")?
        print(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
        return

    if os.path.isdir(directory_path) == False:
        print(f'Error: "{directory}" is not a directory')
        return

    for item in os.listdir(directory_path):
        item_path = os.path.join(directory_path, item)
        print(f"- {item}: file_size={os.path.getsize(item_path)}, is_dir={os.path.isdir(item_path)}")
