import os
import subprocess


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_directory_abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(
            working_directory_abs_path, file_path))
        # Will be True or False
        valid_target_dir = os.path.commonpath(
            [working_directory_abs_path, target_dir]) == working_directory_abs_path
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_dir.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        # return f'Success: "{directory}" is within the working directory'
        command = ["python", target_dir]
        if args:
            command.extend(args)
        sub_process_result = subprocess.run(command,
                                            cwd=working_directory_abs_path, capture_output=True, text=True, timeout=30)
        output_parts = []
        if sub_process_result.returncode:
            output_parts.append(
                f"Process exited with code {sub_process_result.returncode}")
        if not sub_process_result.stdout and not sub_process_result.stderr:
            output_parts.append("No output produced")
        if sub_process_result.stdout:
            output_parts.append(
                f"STDOUT:{sub_process_result.stdout}")
        if sub_process_result.stderr:
            output_parts.append(
                f"STDERR:{sub_process_result.stderr}")
        return "\n".join(output_parts)

    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs a Python file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to run, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "description": "Optional arguments to pass to the Python script",
                    "items": {
                        "type": "string",
                    },
                }
            }, "required": ["file_path"]
        },
    },
}
