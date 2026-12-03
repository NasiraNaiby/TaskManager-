# def validate_title(title: str):
#     pass ==================================== RED 


def validate_title(title: str):
    if title == "":
        raise ValueError("Le titre ne peut pas être vide.")