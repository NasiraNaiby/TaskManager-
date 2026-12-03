# def validate_title(title: str):
#     pass ==================================== RED 

def validate_title(title: str) -> None:
    if not title.strip():
        raise ValueError("Le titre ne peut pas être vide.")


def create_task(
    user_id: int,
    title: str,
    description: str | None = None
):
    pass