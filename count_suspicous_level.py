from list_validator import is_list_of_special_dicts


def files_by_suspicious_level(suspicious_files: list[dict[str, str]]) -> None:
    """
        Function that counts and displays the amount of files in each suspicious levels.

        Args:
          suspicious_files (list[dict[str, str]]): A list of dictionaries, each representing file's details
                                                   from last scan.

        Returns: None

        Raises:
          TypeError: If 'suspicious_files' is not a list of dictionaries with the required keys.
    """
    # Validate that 'suspicious_files' is list of dictionaries with the required keys.
    if not is_list_of_special_dicts(suspicious_files):
        raise TypeError("'suspicious_files' must be a list of dictionaries with required keys.")

    # Count occurrences of each suspicious level
    level_counts = {"1": 0, "2": 0, "3": 0}

    # Iterate through each file in suspicious_files and count suspicion_level occurrences.
    for file in suspicious_files:
        if file["suspicion_level"] in level_counts:
            level_counts[file["suspicion_level"]] += 1

    # Display the results
    print("\n📊 Suspicious level Count:")
    print("=" * 40)

    # Iterate through each item in the dictionary to print
    for level, count in level_counts.items():
        print(f"🛑 Suspicion level {level}: {count} files")
    print("=" * 40)
