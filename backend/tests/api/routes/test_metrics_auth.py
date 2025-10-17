from sqlmodel import Session

from app import crud
from app.models import UserCreate, UserRole
from app.core.config import settings


def create_user_and_get_headers(client, db: Session, email: str, password: str, role: UserRole):
    user_in = UserCreate(email=email, password=password, role=role)
    crud.create_user(session=db, user_create=user_in)
    r = client.post(f"{settings.API_V1_STR}/login/access-token", data={"username": email, "password": password})
    tokens = r.json()
    return {"Authorization": f"Bearer {tokens['access_token']}"}


def test_metrics_admin_allowed(client, superuser_token_headers):
    r = client.get(f"{settings.API_V1_STR}/users/metrics", headers=superuser_token_headers)
    assert r.status_code == 200


def test_metrics_manager_allowed(client, db: Session):
    email = "manager@example.com"
    password = "passw0rd123"
    headers = create_user_and_get_headers(client=client, db=db, email=email, password=password, role=UserRole.manager)
    r = client.get(f"{settings.API_V1_STR}/users/metrics", headers=headers)
    assert r.status_code == 200


def test_metrics_member_forbidden(client, db: Session):
    email = "member@example.com"
    password = "passw0rd123"
    headers = create_user_and_get_headers(client=client, db=db, email=email, password=password, role=UserRole.member)
    r = client.get(f"{settings.API_V1_STR}/users/metrics", headers=headers)
    assert r.status_code == 403
