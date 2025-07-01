import os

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
        
        # use subproccess.run to run the python file, timeout in 30 seconds
        

    except:
        pass