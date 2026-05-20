import re

def normalize_label(label):
    """
    Normalizes a label by:
    1. Converting to lowercase
    2. Replacing non-alphanumeric characters (like _, /, -) with spaces
    3. Trimming extra whitespace
    4. Capitalizing the first letter of each word (Title Case)

    This ensures that 'Turtle/tortoise', 'Turtle_Tortoise', and 'turtle tortoise'
    all match consistently.
    """
    if not label or not isinstance(label, str):
        return label

    # Replace non-alphanumeric characters with spaces
    normalized = re.sub(r'[^a-zA-Z0-9]', ' ', label)

    # Remove extra spaces and convert to title case
    normalized = ' '.join(normalized.split()).title()

    return normalized
