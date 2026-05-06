from list_validator import is_list_of_special_dicts
from scanner import display_scan_results


def file_extension_suspicious(suspicious_files: list[dict[str, str]], ext_to_find: str) -> None:
    """
        Function that displays the suspicious files with specific extension (form the user) from the last scan.

       Args:
           suspicious_files (list[dict[str, str]]): A list of dictionaries, each representing file's details
                                                    from last scan.
           ext_to_find (str): extension to display file's info the in  the last scan.

       Returns: None

       Raises:
           TypeError: If 'suspicious_files' is not a list of dictionaries with the required keys,
                      or if ext_to_find is not string.
       """
    # Validate that 'suspicious_files' is list of dictionaries with the required keys.
    if not is_list_of_special_dicts(suspicious_files):
        raise TypeError("'suspicious_files' must be a list of dictionaries with required keys.")

    # Validate that 'ext_to_find' is string.
    if type(ext_to_find) != str:
        raise TypeError("Extension to find must be string only.")

    # Initialize an empty list to store details about suspicious files with specific extension from the last scan.
    suspicious_ext_filtered = []

    # Iterate over each item in the suspicious_files and added to result if extension is
    for file in suspicious_files:
        if file["extension"] == ext_to_find:
            suspicious_ext_filtered.append(file.copy())  # Create a copy to avoid change the original data

    if not suspicious_ext_filtered:
        print("There is no suspicious file with that Extension in the last scan!")
        return

    # Display the results of suspicious_ext_filtered.
    display_scan_results(suspicious_ext_filtered)



