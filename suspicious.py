from list_validator import is_list_of_special_dicts, is_list_of_str


def detect_suspicious_files(scan_results: list[dict[str, str]], suspicious_extensions: list[str],
                            suspicious_names: list[str], safe_files: list[str],
                            max_size: int = 10 * 1024 * 1024) -> list[dict[str, str]]:
    """
     Detects suspicious files from the last scan (given list) based on the following criteria:
      - The file name is in the list of suspicious names.
      - The file extension is in the list of suspicious extensions.
      - The file size exceeds the specified maximum size (default is 10MB).

    Args:
        scan_results (list[dict[str, str]]): A list of dictionaries, each representing file's details from last scan.
        suspicious_extensions (list[str]): A list of suspicious file extensions.
        suspicious_names (list[str]): A list of suspicious file names.
        safe_files (list[str]): A list of file names (with extensions 'example.txt')
                                that are considered safe and should be ignored.
        max_size (int, optional): The maximum allowed file size in bytes. Defaults to 10MB (10 * 1024 * 1024).

    Returns:
        A list of dictionaries representing suspicious files.
        Each dictionary contains file details and suspicion level.

    Raises:
        TypeError: If 'scan_results' is not a list of dictionaries with the required keys,
                   or if 'suspicious_extensions', 'suspicious_names', 'safe_files'
                   all are not lists of strings.
        ValueError: If 'max_size' is not a positive integer.
    """

    if type(max_size) is not int or max_size < 0:
        raise ValueError("max_size must be a positive integer")

    # Validates 'scanned_files' is a list of dictionaries with required keys.
    if not is_list_of_special_dicts(scan_results):
        raise TypeError("'scanned_files' must be a list of dictionaries with required keys.")

    # Validate that all suspicious extensions, names,safe files all are lists of str.
    if not all(is_list_of_str(files) for files in [suspicious_names, suspicious_extensions, safe_files]):
        raise TypeError("'suspicious_extensions', 'suspicious_names', 'safe_files' all must be lists of str")

    # Initialize an empty list to store suspicious files
    suspicious_files = []

    # Iterate over all files in the given list (directory)
    for file in scan_results:

        # Skip files that marked as safe
        filename_with_extension = ".".join([file["name"], file["extension"]])
        if filename_with_extension in safe_files:
            continue

        # Initialize suspicion level to '0' for each file
        suspicion_level = 0

        # Check if the file name is in the list of suspicious_names
        if file["name"] in suspicious_names:
            suspicion_level += 1

        # Check if the file extension is in the list of suspicious_extensions
        if file["extension"].lower() in suspicious_extensions:
            suspicion_level += 1

        # Check if the file size exceeds the defined threshold (default 10 MB)
        if int(file["size"]) > max_size:
            suspicion_level += 1

        # If suspicion level is greater than 0, Append file details to suspicious files list
        if suspicion_level > 0:
            file_entry = file.copy()  # Create a copy to avoid change the original data
            file_entry["suspicion_level"] = str(suspicion_level)  # Store the suspicion level
            suspicious_files.append(file_entry)  # Add the file to the suspicious list

    # Return suspicious files as list of dictionaries
    return suspicious_files
