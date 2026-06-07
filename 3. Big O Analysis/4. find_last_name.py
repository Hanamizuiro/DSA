def find_last_name(names_dict: dict[str, str], first_name: str) -> str | None:
    if first_name not in names_dict:
        return None
    return names_dict.get(first_name)
    