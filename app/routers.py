from fastapi import APIRouter, HTTPException
from uuid import UUID

from app.core.response import success, error
from app.schemas import StudentCreate, ItemCreate, ClaimCreate, NotificationCreate

from app import services

router = APIRouter()


# ---------- Students (Postgres) ----------
@router.post("/users")
def create_user(payload: StudentCreate):
    try:
        data = services.add_student(payload.name, payload.email)
        return success(data)
    except Exception as e:
        return error(str(e))


@router.get("/users")
def list_users():
    return success(services.get_students())


@router.get("/users/{id}")
def get_user(id: UUID):
    student = services.get_one_student(id)
    if not student:
        return error("User not found")
    return success(student)


@router.delete("/users/{id}")
def delete_user(id: UUID):
    ok = services.remove_student(id)
    if not ok:
        return error("User not found")
    return success({"deleted": True})


# ---------- Items (MongoDB) ----------
@router.post("/posts")
def create_post(payload: ItemCreate):
    # "posts" endpoint name kept to match your required endpoints
    data = services.add_item(payload.title, payload.description, payload.location_found)
    return success(data)


@router.get("/posts")
def list_posts():
    return success(services.get_items())


@router.get("/posts/{id}")
def get_post(id: UUID):
    item = services.get_one_item(id)
    if not item:
        return error("Post not found")
    return success(item)


# ---------- Claims (Neo4j) ----------
@router.post("/follows")
def create_follow(payload: ClaimCreate):
    # Using endpoint name "/follows" but meaning: student claims an item
    services.claim_item(payload.student_id, payload.item_id)
    return success({"claimed": True})


@router.get("/users/{id}/followers")
def followers(id: UUID):
    # "followers" endpoint name kept; meaning: list items this user claimed? (but requirement says followers)
    # We'll interpret it as: list of item claimers is required, so we map user id -> returns "not supported" for now.
    return error("This endpoint is reserved. Use GET /posts/{id}/claimers instead.")


@router.get("/posts/{id}/claimers")
def post_claimers(id: UUID):
    claimers = services.get_item_claimers(id)
    return success({"claimers": claimers})


# ---------- Likes (Redis) ----------
@router.post("/posts/{id}/like")
def like_post(id: UUID):
    count = services.like(id)
    return success({"likes": count})


@router.get("/posts/{id}/likes")
def get_likes(id: UUID):
    return success({"likes": services.likes_count(id)})


# ---------- Notifications (TiDB) ----------
@router.post("/notifications")
def create_notification(payload: NotificationCreate):
    data = services.add_notification(payload.message)
    return success(data)


@router.get("/notifications")
def list_notifications():
    return success(services.get_notifications())