import os


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        MAX_CHARS = 10000
        working_directory_abs_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(
            working_directory_abs_path, file_path))
        # Will be True or False
        valid_target_file = os.path.commonpath(
            [working_directory_abs_path, target_file]) == working_directory_abs_path
        if not valid_target_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        with open(target_file, mode='r') as f:
            content = f.read(MAX_CHARS)
            # After reading the first MAX_CHARS...
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return content

    except Exception as e:
        return f'  Error: {e}'


schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads the contents of a file (up to MAX_CHARS)",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to read, relative to the working directory",
                },
            }, "required": ["file_path"]
        },
    },
}
