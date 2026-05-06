def read_suspicious_criteria(file_to_read: str) -> list[str]:
    """
    Reads the content of a file and returns it as a list of lines.

    Args:
        file_to_read (str): The path to the file to read from.

    Returns:
        list[str]: A list of lines from the file, each line is element in list

    Raises:
        FileNotFoundError: If the specified file does not exist.
        PermissionError: If there are permission issues when accessing the file.
        OSError: If the file path is invalid or any other OS-related error occurs.
    """
    try:
        with open(file_to_read, 'r', encoding='utf-8') as f:

            # Read the file contents and split them into a list of lines.
            file_contents = f.read().splitlines()

            # Return the list of lines from the file.
            return file_contents

    except FileNotFoundError:
        raise FileNotFoundError(f"The file {file_to_read} doesn't exist")
    except PermissionError:
        raise PermissionError(f"You don't have permission to read from {file_to_read}")
    except OSError:
        raise OSError("The given file path's type is invalid")
