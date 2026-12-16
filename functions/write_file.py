import os


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_directory_abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(
            working_directory_abs_path, file_path))
        # Will be True or False
        valid_target_dir = os.path.commonpath(
            [working_directory_abs_path, target_dir]) == working_directory_abs_path
        if not valid_target_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_dir):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        # return f'Success: "{directory}" is within the working directory'
        os.makedirs(os.path.dirname(target_dir), mode=0o777, exist_ok=True)
        with open(target_dir, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f'Error: {e}'


schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes or overwrites content to a file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to writing or overwriting, relative to the working directory",
                },
                "content": {"type": "string",
                            "description": "content of the file"}
            }, "required": ["file_path", "content"]
        },
    },
}
