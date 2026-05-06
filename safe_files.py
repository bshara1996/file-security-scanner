from list_validator import is_list_of_str


def mark_file_safe(file_name: str, safe_files: list[str]) -> list[str]:
    """
      Marks a specified file as safe by adding its name to the set of safe files.

      Args:
          file_name (str): The name of the file to mark as safe (including extension - "example.txt").
          safe_files (list[str]): A list containing the names of files that are marked as safe.

      Returns:
          list[str] : The updated list of safe files, with the newly marked file added.

      Raises:
          TypeError: If 'file_name' is not a string, or if 'safe_files' is not a list of strings.
      """

    # Validates file_name is a string.
    if type(file_name) is not str:
        raise TypeError(f"'{file_name}' must be string.")

    # Validates safe_files is a list of strings
    if not is_list_of_str(safe_files):
        raise TypeError("'safe_files' all must be lists of str")

    # If the file is already in the safe_files list, print a message for it.
    if file_name in safe_files:
        print(f"🛡️️File '{file_name}' already marked as safe.")

    else:
        safe_files.append(file_name)
        print(f"🛡️File '{file_name}' has been marked as safe.")

    return safe_files  # Return the updated list of safe files
