def readfile(fpath: str) -> list[str]:
    """Read the file"""
    with open(fpath, "r") as f:
        return f.readlines()
