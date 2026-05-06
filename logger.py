import secrets
import time

from list_validator import is_list_of_special_dicts


def generate_log_file_name() -> str:
    """
    Generates a unique log file name using a Unix timestamp and a 64-byte salt:
        - Get the current Unix timestamp (seconds since epoch).
        - Generate a 64-byte salt in hexadecimal format.

    Returns:
        str: The generated log file name formatted with the timestamp and salt.
    """
    timestamp = int(time.time())
    salt = secrets.token_hex(64)
    return f"{timestamp}_{salt}.log"


def log_suspicious_files(suspicious_files: list[dict[str, str]]) -> None:
    """
     Logs details of suspicious files (if any are found) into a uniquely named log file.
         - The function generates a unique log file name using a Unix timestamp and a 64-byte salt.
         - It writes file's details: file name, extension, size, suspicion level, and full path.
         - If no suspicious files are found, it prints a message for it.

     Args:
         suspicious_files (list[dict[str, str]]): A list of dictionaries containing file details.
                                                 Each dictionary must include keys:
                                                 'name', 'extension', 'size', 'suspicion_level', and 'path'.

     Returns: None

     Raises:
        TypeError: If 'suspicious_files' is not a valid list of dictionaries with required keys.
        Exception: If an error occurs while writing the log file.
     """

    # Validates 'suspicious_files' is a list of dictionaries with required keys.
    if not is_list_of_special_dicts(suspicious_files):
        raise TypeError("'suspicious_files' must be a list of dictionaries with required keys.")

    if not suspicious_files:
        print("⚠️No suspicious files to log.")
        return

    try:
        # Generate a unique log file name
        log_filename = generate_log_file_name()

        # Create unique log file
        with open(log_filename, "w", encoding="utf-8") as log_file:

            # Write header for log file
            log_file.write(f"{'=' * 40} Log For Suspicion Files {'=' * 40}\n\n")

            # Iterate over each suspicious file to write its details to the log file.
            for file in suspicious_files:
                log_file.write(f"Name: {file['name']} | Extension: {file['extension']} | "
                               f"Size: {file['size']} bytes | Suspicion Level: {file['suspicion_level']} | "
                               f"Path: {file['path']}\n")

        print(f"✅Suspicious files logged in: {log_filename}")

    except Exception as e:
        raise Exception(f"Error occurred during writing log file: {e}")
