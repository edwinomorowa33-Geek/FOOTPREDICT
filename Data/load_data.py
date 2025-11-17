import pandas as pd  #import the pandas function
import os  #importing the os function to operate the working directory. 
# creating a function to load the working directory. 
def change_directory(target_dir):
    """
    Change the current working directory to the specified target directory.
    Parameters:
    target_dir (str): The path of the target directory.
    
    Returns:
    str: The new current working directory.
    """
    try:
        os.chdir(target_dir)
        print(f"Directory changed to: {target_dir}")
    except FileNotFoundError:
        print(f"Error: Directory {target_dir} does not exist.")
    except Exception as e:
        print(f"Error: {str(e)}")
    
    return os.getcwd()

def load_file(file_name, encoding='utf-8'):
    """
    Load a file from the current working directory.

    Parameters:
    file_name (str): Name of the file to load (e.g., 'data.csv').
    encoding (str): Encoding used to load the file, default is 'utf-8'.

    Returns:
    pd.DataFrame: Loaded file as a pandas DataFrame (if CSV).
    """
    try:
        # Check if the file exists
        if os.path.exists(file_name):
            print(f"Attempting to load file: {file_name}")
            data = pd.read_csv(file_name, encoding=encoding)  # Load CSV file
            print(f"File '{file_name}' loaded successfully.")
            return data
        else:
            print(f"Error: File '{file_name}' not found in the current directory: {os.getcwd()}")
            return None
    except UnicodeDecodeError as ude:
        print(f"UnicodeDecodeError: {str(ude)}. Try using a different encoding (e.g., 'latin-1').")
        return None
    except Exception as e:
        print(f"Error loading file: {str(e)}")
        return None
    
    