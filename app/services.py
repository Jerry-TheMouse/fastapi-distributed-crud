from uuid import UUID
from app.core.response import error
from app import repositories as repo


def init_tables() -> None:
    """Create basic tables in Postgres and TiDB (no migrations)."""
    repo.pg_init()
    repo.tidb_init()


# Students
def add_student(name: str, email: str):
    return repo.create_student(name, email)


def get_students():
    return repo.list_students()


def get_one_student(student_id: UUID):
    student = repo.get_student(student_id)
    if not student:
        return None
    return student


def remove_student(student_id: UUID) -> bool:
    return repo.delete_student(student_id)


# Items
def add_item(title: str, description: str | None, location_found: str):
    return repo.create_item(title, description, location_found)


def get_items():
    return repo.list_items()


def get_one_item(item_id: UUID):
    return repo.get_item(item_id)


# Claims
def claim_item(student_id: UUID, item_id: UUID) -> None:
    repo.create_claim(student_id, item_id)


def get_item_claimers(item_id: UUID):
    return repo.list_claimers(item_id)


# Likes
def like(item_id: UUID) -> int:
    return repo.like_item(item_id)


def likes_count(item_id: UUID) -> int:
    return repo.get_item_likes(item_id)


# Notifications
def add_notification(message: str):
    return repo.create_notification(message)


def get_notifications():
    return repo.list_notifications()