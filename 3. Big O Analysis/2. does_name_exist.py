def does_name_exist(
    first_names: list[str], last_names: list[str], full_name: str
) -> bool:
    for fnames in first_names:
        for lnames in last_names:
            combined_name = fnames + " " + lnames
            if combined_name == full_name:
                return True
    return False
                    
