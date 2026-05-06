from list_validator import is_list_of_special_dicts


def display_statistics(scan_results: list[dict[str, str]], suspicious_files: list[dict[str, str]]) -> None:
    """
    Displays statistics for the directory last scanned:
      - Total number of files in the directory.
      - Total number of suspicious files in the directory.
      - Number of unique file extensions in the directory.
      - The largest and smallest file by size.

    Args:
        scan_results (list[dict[str, str]]): A list of directory last scan results to analyze.

        suspicious_files (list[dict[str, str]]): A list of last suspicious files in the directory to analyze.

    Returns: None

    Raises:
        TypeError: If 'scan_results' or 'suspicious_files' is not a list of dictionaries with the required keys.
    """

    # Validate that both 'scan_results' and 'suspicious_files' are lists of dictionaries with the required keys.
    if not all(is_list_of_special_dicts(files) for files in [scan_results, suspicious_files]):
        raise TypeError("'scan_results' and 'suspicious_files' must be a list of dictionaries with required keys.")

    # If no files in the last scan, notify the user and exit the function.
    if not scan_results:
        print("No files to analyze. The directory does not contain any files.")
        return

    total_files = len(scan_results)  # Total number of files in last scan results.
    total_suspicious = len(suspicious_files)  # Total number of suspicious files of the last scan.

    # Calculate the number of unique extensions by creating a set of extensions.
    total_unique_extensions = len({file["extension"] for file in scan_results})

    # Initialize smallest and largest file with the first file in the last scan results.
    smallest_file = scan_results[0]
    largest_file = scan_results[0]

    # Iterate over the remaining files to find the smallest and largest based on file size.
    for file in scan_results[1:]:

        # Convert file sizes to integers to ensure proper numeric comparison.
        if int(file["size"]) < int(smallest_file["size"]):
            smallest_file = file
        if int(file["size"]) > int(largest_file["size"]):
            largest_file = file

    # Display the statistics gathered from the last scan
    print("=" * 16 + " 🛡️Scan Statistics🛡️ " + "=" * 16)
    print(f"📂{'Total files':20} {total_files}")
    print(f"🚨{'Suspicious files':20} {total_suspicious}")
    print(f"⚙️{'Unique extensions':20} {total_unique_extensions}")
    print(f"🔽{'Smallest file':20} {smallest_file['name']} ({smallest_file['size']} bytes)")
    print(f"🔼{'Largest file':20} {largest_file['name']} ({largest_file['size']} bytes)")
    print("=" * 52)
