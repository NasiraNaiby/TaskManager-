# def validate_title(title: str):
#     pass ==================================== RED 


def validate_title(title: str):
    if title.strip() == "":
        raise ValueError("Le titre ne peut pas être vide.")