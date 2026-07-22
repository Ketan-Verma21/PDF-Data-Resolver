"""Small string helpers shared by the row resolver and extractor."""


def is_blank(value):
    text = str(value).strip()
    return text == "" or text.lower() == "nan"


def safe_folder(text):
    for ch in ["/", "\\", ":"]:
        text = text.replace(ch, "-")
    for ch in ["*", "?", '"', "<", ">", "|"]:
        text = text.replace(ch, "")
    return text
