from list_validator import is_list_of_str, is_list_of_special_dicts


def calculate_safe_files_size(scan_results: list[dict[str, str]], safe_files: list[str]) -> float:
    """
    Calculates the total size of safe files in (MB).

    Args:
        scan_results (list[dict[str, str]]): A list of dictionaries, each representing file's details from last scan.
        safe_files (list[str]): A list of filenames (including extensions 'example.txt') that are considered safe.

    Returns:
        float: The total size of safe files in MB.

    Raises:
        TypeError: If 'safe_files' is not a list of strings or 'scan_results' is not a list of dictionaries with
                    the required keys.
    """
    # Validate that  safe files is lists of str.
    if not is_list_of_str(safe_files):
        raise TypeError("'safe_files' must be lists of str")

    # Validates 'scanned_files' is a list of dictionaries with required keys.
    if not is_list_of_special_dicts(scan_results):
        raise TypeError("'scanned_files' must be a list of dictionaries with required keys.")

    # Initialize the total size counter.
    total_size = 0

    # Iterate through each file in the scan results.
    for file in scan_results:
        # Construct the full filename (name + extension).
        filename_with_extension = ".".join([file["name"], file["extension"]])
        if filename_with_extension in safe_files:
            total_size += int(file['size'])

    # Convert to MB and round to two decimal places
    return round(total_size / 1024 / 1024, 2)
