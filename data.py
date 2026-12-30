from models import User
from uuid import uuid4
from faker import Faker

fake = Faker()


def exists_user() -> User:
    return User(email="sveta548@smd.com", password="Password123!")

def new_user() -> User:
    return User(email=f"{fake.first_name().lower()}_{uuid4().hex[:8]}@hfyt.bnh", password="Qwerty122!")