import os

from list_validator import is_list_of_special_dicts


def delete_suspicious_files(suspicious_files: list[dict[str, str]]) -> None:
    """
    Deletes suspicious files from the last scan after user confirmation.

    Args:
        suspicious_files (list[dict[str, str]]): A list of dictionaries  with required keys.

    Returns: None

      Raises:
        TypeError: If 'suspicious_files' not list of dictionary with required keys.
    """

    # Validates 'suspicious_files' is a list of dictionaries with required keys.
    if not is_list_of_special_dicts(suspicious_files):
        raise TypeError("'suspicious_files' must be a list of dictionaries with required keys.")

    # Check if there are no suspicious files to delete.
    if not suspicious_files:
        print("⚠️No suspicious files to delete.")
        return

    # Display all suspicious files to be deleted (path, size).
    print("\nSuspicious Files to be Deleted:")
    for file in suspicious_files:
        print(f"  - {file['path']} ({file['size']} bytes)")

    # Ask the user for confirmation to proceed with deletion.
    confirm = input("\nAre you sure you want to delete all suspicious files? (yes/no): ").strip().lower()

    # If the user does not confirm, cancel the deletion and exit the function.
    if confirm != "yes":
        print("Deletion canceled.")
        return

    # Start deleting the suspicious files
    print("\nDeleting suspicious files...")
    for file in suspicious_files:
        try:
            os.remove(file["path"])
            print(f"✅ Deleted: {file['name']} (Path: {file['path']})")
        except FileNotFoundError:
            print(f"⚠️ Error: File not found: {file['name']}")
        except PermissionError:
            print(f"⛔ Error: No permission to delete: {file['name']}")
        except Exception as e:
            print(f"❌ Error deleting {file['name']}: {e}")

    # Notify the user that the deletion process has been completed
    print("\nDeletion process completed.")
