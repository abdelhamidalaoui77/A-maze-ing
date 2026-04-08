# """
# Configuration parsing module.

# Reads and validates the configuration file for the maze generator.
# Ensures all required fields are present and correctly formatted.
# """

# import os

# VALID_KEYS = {
#     "WIDTH",
#     "HEIGHT",
#     "ENTRY",
#     "EXIT",
#     "PERFECT",
#     "SEED",
#     "OUTPUT_FILE",
# }


# def parse_config_file(filepath: str) -> dict:
#     """Read raw config file and extract key-value pairs."""
#     config = {}

#     try:
#         with open(filepath, "r") as file:
#             lines = file.readlines()
#     except FileNotFoundError:
#         raise ValueError(f"Config file '{filepath}' not found.")
#     except PermissionError:
#         raise ValueError(f"No read permission for '{filepath}'.")

#     for line_num, line in enumerate(lines, 1):
#         line = line.strip()

#         # Ignore comments and empty lines
#         if not line or line.startswith("#"):
#             continue

#         if "=" not in line:
#             raise ValueError(f"Invalid format at line {line_num}: '{line}'")

#         key, value = line.split("=", 1)
#         key = key.strip().upper()
#         value = value.strip()

#         if key not in VALID_KEYS:
#             raise ValueError(f"Invalid key '{key}' at line {line_num}")

#         if key in config:
#             raise ValueError(f"Duplicate key '{key}' at line {line_num}")

#         config[key] = value

#     return config


# # =========================
# # VALIDATION FUNCTIONS
# # =========================

# def parse_dimensions(config: dict) -> None:
#     """Validate WIDTH and HEIGHT."""
#     try:
#         width = int(config.get("WIDTH"))
#         height = int(config.get("HEIGHT"))
#     except (TypeError, ValueError):
#         raise ValueError("WIDTH and HEIGHT must be integers.")

#     if not (10 <= width <= 30):
#         raise ValueError("WIDTH must be between 10 and 30.")
#     if not (10 <= height <= 30):
#         raise ValueError("HEIGHT must be between 10 and 30.")

#     config["WIDTH"] = width
#     config["HEIGHT"] = height


# def parse_entry_exit(config: dict) -> None:
#     """Validate ENTRY and EXIT positions."""
#     try:
#         ex, ey = map(int, config.get("ENTRY").split(","))
#         qx, qy = map(int, config.get("EXIT").split(","))
#     except Exception:
#         raise ValueError("ENTRY and EXIT must be in format 'x,y' with integers.")

#     width = config["WIDTH"]
#     height = config["HEIGHT"]

#     if not (0 <= ex < width and 0 <= ey < height):
#         raise ValueError("ENTRY is out of maze bounds.")
#     if not (0 <= qx < width and 0 <= qy < height):
#         raise ValueError("EXIT is out of maze bounds.")

#     if (ex, ey) == (qx, qy):
#         raise ValueError("ENTRY and EXIT must be different.")

#     config["ENTRY"] = (ex, ey)
#     config["EXIT"] = (qx, qy)


# def parse_perfect(config: dict) -> None:
#     """Validate PERFECT flag."""
#     value = config.get("PERFECT", "").lower()

#     if value == "true":
#         config["PERFECT"] = True
#     elif value == "false":
#         config["PERFECT"] = False
#     else:
#         raise ValueError("PERFECT must be 'True' or 'False'.")


# def parse_seed(config: dict) -> None:
#     """Validate SEED (int or None)."""
#     value = config.get("SEED")

#     if value is None or value.lower() == "none":
#         config["SEED"] = None
#         return

#     try:
#         config["SEED"] = int(value)
#     except ValueError:
#         raise ValueError("SEED must be an integer or 'None'.")


# def parse_output_file(config: dict) -> None:
#     """Validate output file path."""
#     filename = config.get("OUTPUT_FILE")

#     if not filename:
#         raise ValueError("OUTPUT_FILE is required.")

#     directory = os.path.dirname(os.path.abspath(filename)) or "."

#     if not os.access(directory, os.W_OK):
#         raise ValueError(f"No write permission in directory: {directory}")

#     config["OUTPUT_FILE"] = filename


# # =========================
# # MAIN ENTRY POINT
# # =========================

# def get_config(filepath: str) -> dict:
#     """Parse and validate the full configuration."""
#     config = parse_config_file(filepath)

#     # Validate all required fields
#     required = VALID_KEYS
#     missing = required - config.keys()
#     if missing:
#         raise ValueError(f"Missing keys: {', '.join(missing)}")

#     parse_dimensions(config)
#     parse_entry_exit(config)
#     parse_perfect(config)
#     parse_seed(config)
#     parse_output_file(config)

#     return config

import os

VALID_KEYS = {
    "WIDTH",
    "HEIGHT",
    "ENTRY",
    "EXIT",
    "PERFECT",
    "SEED",
    "OUTPUT_FILE",
}


def parse_config_file(filepath: str) -> dict:
    """Read raw config file and extract key-value pairs."""
    config = {}

    try:
        with open(filepath, "r") as file:
            lines = file.readlines()
    except FileNotFoundError:
        raise ValueError(f"Config file '{filepath}' not found.")
    except PermissionError:
        raise ValueError(f"No read permission for '{filepath}'.")

    for line_num, line in enumerate(lines, 1):
        line = line.strip()

        if not line or line.startswith("#"):
            continue

        if "=" not in line:
            raise ValueError(f"Invalid format at line {line_num}: '{line}'")

        key, value = line.split("=", 1)
        key = key.strip().upper()
        value = value.strip()

        if key not in VALID_KEYS:
            raise ValueError(f"Invalid key '{key}' at line {line_num}")

        if key in config:
            raise ValueError(f"Duplicate key '{key}' at line {line_num}")

        if value == "":
            raise ValueError(f"Empty value for '{key}' at line {line_num}")

        config[key] = value

    return config


# =========================
# VALIDATION FUNCTIONS
# =========================

def parse_dimensions(config: dict) -> None:
    try:
        width = int(config["WIDTH"])
        height = int(config["HEIGHT"])
    except (KeyError, ValueError):
        raise ValueError("WIDTH and HEIGHT must be valid integers.")

    if not (10 <= width <= 30):
        raise ValueError("WIDTH must be between 10 and 30.")
    if not (10 <= height <= 30):
        raise ValueError("HEIGHT must be between 10 and 30.")

    config["WIDTH"] = width
    config["HEIGHT"] = height


def parse_entry_exit(config: dict) -> None:
    try:
        ex, ey = map(int, config["ENTRY"].split(","))
        qx, qy = map(int, config["EXIT"].split(","))
    except Exception:
        raise ValueError("ENTRY and EXIT must be in format 'x,y'.")

    width = config["WIDTH"]
    height = config["HEIGHT"]

    if not (0 <= ex < width and 0 <= ey < height):
        raise ValueError("ENTRY is out of bounds.")
    if not (0 <= qx < width and 0 <= qy < height):
        raise ValueError("EXIT is out of bounds.")

    if (ex, ey) == (qx, qy):
        raise ValueError("ENTRY and EXIT must be different.")

    config["ENTRY"] = (ex, ey)
    config["EXIT"] = (qx, qy)


def parse_perfect(config: dict) -> None:
    value = config["PERFECT"].strip().lower()

    if value == "true":
        config["PERFECT"] = True
    elif value == "false":
        config["PERFECT"] = False
    else:
        raise ValueError("PERFECT must be 'True' or 'False'.")


def parse_seed(config: dict) -> None:
    value = config["SEED"].strip()

    if value.lower() == "none":
        config["SEED"] = None
        return

    try:
        config["SEED"] = int(value)
    except ValueError:
        raise ValueError("SEED must be an integer or 'None'.")


def parse_output_file(config: dict) -> None:
    filename = config["OUTPUT_FILE"].strip()

    if not filename:
        raise ValueError("OUTPUT_FILE cannot be empty.")

    # 🔥 Ensure it's a file, not directory
    if filename.endswith("/"):
        raise ValueError("OUTPUT_FILE must be a file, not a directory.")

    directory = os.path.dirname(os.path.abspath(filename)) or "."

    if not os.path.exists(directory):
        raise ValueError(f"Directory does not exist: {directory}")

    if not os.access(directory, os.W_OK):
        raise ValueError(f"No write permission in directory: {directory}")

    config["OUTPUT_FILE"] = filename


# =========================
# MAIN ENTRY POINT
# =========================

def get_config(filepath: str) -> dict:
    config = parse_config_file(filepath)

    missing = VALID_KEYS - config.keys()
    if missing:
        raise ValueError(f"Missing keys: {', '.join(sorted(missing))}")

    parse_dimensions(config)
    parse_entry_exit(config)
    parse_perfect(config)
    parse_seed(config)
    parse_output_file(config)

    return config
