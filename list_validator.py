def is_list_of_special_dicts(list_to_check: list[dict[str, str]]) -> bool:
    """
    Validates a list of dictionaries where each dictionary represents a file details.
    Each dictionary must contain the following keys:
    'name', 'extension', 'size', and 'suspicion_level'.

    Args:
        list_to_check (list): A list of dictionaries to be validated.

    Returns:
        bool: True if the list is valid format, False otherwise.
    """
    # Check if the input is a list.
    if type(list_to_check) is not list:
        return False

    # Check if each item in the list is a dictionary containing required keys.
    if not all(
            type(item) is dict and all(key in item for key in ['name', 'extension', 'size', 'path'])
            for item in list_to_check):
        return False

    # If both checks pass, return True, indicating the list is valid format.
    return True


def is_list_of_str(list_to_check: list[str]) -> bool:
    """
    Validates a list where each item is a string.

    Args:
        list_to_check (list): A list to be validated, where each item should be a string.

    Returns:
        bool: True if all items in the list are strings, False otherwise.
    """
    # Check if the input is a list.
    if type(list_to_check) is not list:
        return False

    # Check if every item in the list is a string.
    if not all(type(item) is str for item in list_to_check):
        return False

    # If both checks pass, return True, indicating the list contains only strings.
    return True
