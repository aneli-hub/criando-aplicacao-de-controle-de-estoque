# services/auth_service.py
from security import verify_password, hash_password
from dao.users_dao import find_by_username, create_user, User

class Session:
    current_user: User | None = None

session = Session()

def login(username: str, password: str) -> bool:
    row = find_by_username(username)
    if not row:
        return False
    id, username, phash, salt, role, is_active, created_at = row
    if not is_active:
        return False
    ok = verify_password(password, phash, salt)
    if ok:
        session.current_user = User(id, username, role, is_active, created_at)
        return True
    return False

def require_admin() -> bool:
    return bool(session.current_user and session.current_user.role == 'admin')

def signup(username: str, password: str, role: str = 'user') -> int:
    ph, salt = hash_password(password)
    return create_user(username, ph, salt, role)
