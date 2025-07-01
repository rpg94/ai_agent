import os

def write_file(working_directory, file_path, content):
    try:
        working_directory_path = os.path.abspath(working_directory)
        dir_file_path = os.path.abspath(os.path.join(working_directory_path, file_path))
        # print(dir_file_path)
        # print(os.path.dirname(dir_file_path))

        if dir_file_path.startswith(working_directory_path) == False:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        if os.path.exists(os.path.dirname(dir_file_path)) == False:
            os.makedirs(dir_file_path)

        
        with open(dir_file_path, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except:
        raise Exception("Error: ")