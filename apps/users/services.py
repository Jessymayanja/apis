from django.db import transaction
from .models import User


@transaction.atomic
def register_user(*, email: str, password: str, phone: str | None = None,
                  first_name: str = "", last_name: str = "") -> User:
    """Create a user. create_user() hashes the password for us."""
    return User.objects.create_user(
        username=email,          # we log in with email; username just mirrors it
        email=email,
        password=password,
        phone=phone,
        first_name=first_name,
        last_name=last_name,
    )