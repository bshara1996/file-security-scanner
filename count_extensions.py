from list_validator import is_list_of_special_dicts, is_list_of_str


def count_suspicious_extensions(scan_results: list[dict[str, str]], suspicious_extensions: list[str]) -> None:
    """
    Counts and displays the number of files for each suspicious extension found in the scan results.

    Args:
        scan_results (list[dict[str, str]]): A list of dictionaries, each representing file's details from last scan.
        suspicious_extensions (list[str]): A list of suspicious file extensions.

    Returns: None

    Raises:
        TypeError: If 'scan_results' is not a list of dictionaries with required keys,
                   or 'suspicious_extensions' is not a list of strings.
    """

    # Validates 'scan_results' is a list of dictionaries with required keys.
    if not is_list_of_special_dicts(scan_results):
        raise TypeError("'suspicious_files' must be a list of dictionaries with required keys.")

    # Validate that all suspicious extensions, names,safe files all are lists of str.
    if not is_list_of_str(suspicious_extensions):
        raise TypeError("'suspicious_names' must be lists of str")

    # Count occurrences of each suspicious extension
    extension_counts = {ext: 0 for ext in suspicious_extensions}

    for file in scan_results:
        if file["extension"] in extension_counts:
            extension_counts[file["extension"]] += 1

    # Filter out extensions that were not found
    extension_counts = {ext: count for ext, count in extension_counts.items() if count > 0}

    if not extension_counts:
        print("⚠️ No suspicious file extensions found in the last scan.")
        return

    # Display the results
    print("\n📊 Suspicious Extensions Count:")
    print("=" * 40)
    for ext, count in extension_counts.items():
        print(f"🛑 {ext}: {count} files")
    print("=" * 40)
