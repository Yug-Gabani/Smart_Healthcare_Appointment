from typing import Optional
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from backend.app.core.config import settings
from backend.app.core.database import get_db
from backend.app.core.security import decode_access_token
from backend.app.models.user import User, UserRole

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl=f"{settings.API_V1_STR}/auth/login",
    auto_error=False,
)
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_get_optional_current_user__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_get_optional_current_user__mutmut)
async def get_optional_current_user(
    db: AsyncSession = Depends(get_db),
    token: Optional[str] = Depends(oauth2_scheme),
) -> Optional[User]:
    """Retrieve current user if authenticated; returns None for guests."""
    if not token:
        return None
    payload = decode_access_token(token)
    if not payload or "sub" not in payload:
        return None
    user_id = payload["sub"]
    result = await db.execute(select(User).where(User.id == int(user_id)))
    user = result.scalars().first()
    if not user or not user.is_active:
        return None
    return user


async def x_get_optional_current_user__mutmut_orig(
    db: AsyncSession = Depends(get_db),
    token: Optional[str] = Depends(oauth2_scheme),
) -> Optional[User]:
    """Retrieve current user if authenticated; returns None for guests."""
    if not token:
        return None
    payload = decode_access_token(token)
    if not payload or "sub" not in payload:
        return None
    user_id = payload["sub"]
    result = await db.execute(select(User).where(User.id == int(user_id)))
    user = result.scalars().first()
    if not user or not user.is_active:
        return None
    return user


async def x_get_optional_current_user__mutmut_1(
    db: AsyncSession = Depends(get_db),
    token: Optional[str] = Depends(oauth2_scheme),
) -> Optional[User]:
    """Retrieve current user if authenticated; returns None for guests."""
    if token:
        return None
    payload = decode_access_token(token)
    if not payload or "sub" not in payload:
        return None
    user_id = payload["sub"]
    result = await db.execute(select(User).where(User.id == int(user_id)))
    user = result.scalars().first()
    if not user or not user.is_active:
        return None
    return user


async def x_get_optional_current_user__mutmut_2(
    db: AsyncSession = Depends(get_db),
    token: Optional[str] = Depends(oauth2_scheme),
) -> Optional[User]:
    """Retrieve current user if authenticated; returns None for guests."""
    if not token:
        return None
    payload = None
    if not payload or "sub" not in payload:
        return None
    user_id = payload["sub"]
    result = await db.execute(select(User).where(User.id == int(user_id)))
    user = result.scalars().first()
    if not user or not user.is_active:
        return None
    return user


async def x_get_optional_current_user__mutmut_3(
    db: AsyncSession = Depends(get_db),
    token: Optional[str] = Depends(oauth2_scheme),
) -> Optional[User]:
    """Retrieve current user if authenticated; returns None for guests."""
    if not token:
        return None
    payload = decode_access_token(None)
    if not payload or "sub" not in payload:
        return None
    user_id = payload["sub"]
    result = await db.execute(select(User).where(User.id == int(user_id)))
    user = result.scalars().first()
    if not user or not user.is_active:
        return None
    return user


async def x_get_optional_current_user__mutmut_4(
    db: AsyncSession = Depends(get_db),
    token: Optional[str] = Depends(oauth2_scheme),
) -> Optional[User]:
    """Retrieve current user if authenticated; returns None for guests."""
    if not token:
        return None
    payload = decode_access_token(token)
    if not payload and "sub" not in payload:
        return None
    user_id = payload["sub"]
    result = await db.execute(select(User).where(User.id == int(user_id)))
    user = result.scalars().first()
    if not user or not user.is_active:
        return None
    return user


async def x_get_optional_current_user__mutmut_5(
    db: AsyncSession = Depends(get_db),
    token: Optional[str] = Depends(oauth2_scheme),
) -> Optional[User]:
    """Retrieve current user if authenticated; returns None for guests."""
    if not token:
        return None
    payload = decode_access_token(token)
    if payload or "sub" not in payload:
        return None
    user_id = payload["sub"]
    result = await db.execute(select(User).where(User.id == int(user_id)))
    user = result.scalars().first()
    if not user or not user.is_active:
        return None
    return user


async def x_get_optional_current_user__mutmut_6(
    db: AsyncSession = Depends(get_db),
    token: Optional[str] = Depends(oauth2_scheme),
) -> Optional[User]:
    """Retrieve current user if authenticated; returns None for guests."""
    if not token:
        return None
    payload = decode_access_token(token)
    if not payload or "XXsubXX" not in payload:
        return None
    user_id = payload["sub"]
    result = await db.execute(select(User).where(User.id == int(user_id)))
    user = result.scalars().first()
    if not user or not user.is_active:
        return None
    return user


async def x_get_optional_current_user__mutmut_7(
    db: AsyncSession = Depends(get_db),
    token: Optional[str] = Depends(oauth2_scheme),
) -> Optional[User]:
    """Retrieve current user if authenticated; returns None for guests."""
    if not token:
        return None
    payload = decode_access_token(token)
    if not payload or "SUB" not in payload:
        return None
    user_id = payload["sub"]
    result = await db.execute(select(User).where(User.id == int(user_id)))
    user = result.scalars().first()
    if not user or not user.is_active:
        return None
    return user


async def x_get_optional_current_user__mutmut_8(
    db: AsyncSession = Depends(get_db),
    token: Optional[str] = Depends(oauth2_scheme),
) -> Optional[User]:
    """Retrieve current user if authenticated; returns None for guests."""
    if not token:
        return None
    payload = decode_access_token(token)
    if not payload or "sub" in payload:
        return None
    user_id = payload["sub"]
    result = await db.execute(select(User).where(User.id == int(user_id)))
    user = result.scalars().first()
    if not user or not user.is_active:
        return None
    return user


async def x_get_optional_current_user__mutmut_9(
    db: AsyncSession = Depends(get_db),
    token: Optional[str] = Depends(oauth2_scheme),
) -> Optional[User]:
    """Retrieve current user if authenticated; returns None for guests."""
    if not token:
        return None
    payload = decode_access_token(token)
    if not payload or "sub" not in payload:
        return None
    user_id = None
    result = await db.execute(select(User).where(User.id == int(user_id)))
    user = result.scalars().first()
    if not user or not user.is_active:
        return None
    return user


async def x_get_optional_current_user__mutmut_10(
    db: AsyncSession = Depends(get_db),
    token: Optional[str] = Depends(oauth2_scheme),
) -> Optional[User]:
    """Retrieve current user if authenticated; returns None for guests."""
    if not token:
        return None
    payload = decode_access_token(token)
    if not payload or "sub" not in payload:
        return None
    user_id = payload["XXsubXX"]
    result = await db.execute(select(User).where(User.id == int(user_id)))
    user = result.scalars().first()
    if not user or not user.is_active:
        return None
    return user


async def x_get_optional_current_user__mutmut_11(
    db: AsyncSession = Depends(get_db),
    token: Optional[str] = Depends(oauth2_scheme),
) -> Optional[User]:
    """Retrieve current user if authenticated; returns None for guests."""
    if not token:
        return None
    payload = decode_access_token(token)
    if not payload or "sub" not in payload:
        return None
    user_id = payload["SUB"]
    result = await db.execute(select(User).where(User.id == int(user_id)))
    user = result.scalars().first()
    if not user or not user.is_active:
        return None
    return user


async def x_get_optional_current_user__mutmut_12(
    db: AsyncSession = Depends(get_db),
    token: Optional[str] = Depends(oauth2_scheme),
) -> Optional[User]:
    """Retrieve current user if authenticated; returns None for guests."""
    if not token:
        return None
    payload = decode_access_token(token)
    if not payload or "sub" not in payload:
        return None
    user_id = payload["sub"]
    result = None
    user = result.scalars().first()
    if not user or not user.is_active:
        return None
    return user


async def x_get_optional_current_user__mutmut_13(
    db: AsyncSession = Depends(get_db),
    token: Optional[str] = Depends(oauth2_scheme),
) -> Optional[User]:
    """Retrieve current user if authenticated; returns None for guests."""
    if not token:
        return None
    payload = decode_access_token(token)
    if not payload or "sub" not in payload:
        return None
    user_id = payload["sub"]
    result = await db.execute(None)
    user = result.scalars().first()
    if not user or not user.is_active:
        return None
    return user


async def x_get_optional_current_user__mutmut_14(
    db: AsyncSession = Depends(get_db),
    token: Optional[str] = Depends(oauth2_scheme),
) -> Optional[User]:
    """Retrieve current user if authenticated; returns None for guests."""
    if not token:
        return None
    payload = decode_access_token(token)
    if not payload or "sub" not in payload:
        return None
    user_id = payload["sub"]
    result = await db.execute(select(User).where(None))
    user = result.scalars().first()
    if not user or not user.is_active:
        return None
    return user


async def x_get_optional_current_user__mutmut_15(
    db: AsyncSession = Depends(get_db),
    token: Optional[str] = Depends(oauth2_scheme),
) -> Optional[User]:
    """Retrieve current user if authenticated; returns None for guests."""
    if not token:
        return None
    payload = decode_access_token(token)
    if not payload or "sub" not in payload:
        return None
    user_id = payload["sub"]
    result = await db.execute(select(None).where(User.id == int(user_id)))
    user = result.scalars().first()
    if not user or not user.is_active:
        return None
    return user


async def x_get_optional_current_user__mutmut_16(
    db: AsyncSession = Depends(get_db),
    token: Optional[str] = Depends(oauth2_scheme),
) -> Optional[User]:
    """Retrieve current user if authenticated; returns None for guests."""
    if not token:
        return None
    payload = decode_access_token(token)
    if not payload or "sub" not in payload:
        return None
    user_id = payload["sub"]
    result = await db.execute(select(User).where(User.id != int(user_id)))
    user = result.scalars().first()
    if not user or not user.is_active:
        return None
    return user


async def x_get_optional_current_user__mutmut_17(
    db: AsyncSession = Depends(get_db),
    token: Optional[str] = Depends(oauth2_scheme),
) -> Optional[User]:
    """Retrieve current user if authenticated; returns None for guests."""
    if not token:
        return None
    payload = decode_access_token(token)
    if not payload or "sub" not in payload:
        return None
    user_id = payload["sub"]
    result = await db.execute(select(User).where(User.id == int(None)))
    user = result.scalars().first()
    if not user or not user.is_active:
        return None
    return user

mutants_x_get_optional_current_user__mutmut['_mutmut_orig'] = x_get_optional_current_user__mutmut_orig # type: ignore # mutmut generated
mutants_x_get_optional_current_user__mutmut['x_get_optional_current_user__mutmut_1'] = x_get_optional_current_user__mutmut_1 # type: ignore # mutmut generated
mutants_x_get_optional_current_user__mutmut['x_get_optional_current_user__mutmut_2'] = x_get_optional_current_user__mutmut_2 # type: ignore # mutmut generated
mutants_x_get_optional_current_user__mutmut['x_get_optional_current_user__mutmut_3'] = x_get_optional_current_user__mutmut_3 # type: ignore # mutmut generated
mutants_x_get_optional_current_user__mutmut['x_get_optional_current_user__mutmut_4'] = x_get_optional_current_user__mutmut_4 # type: ignore # mutmut generated
mutants_x_get_optional_current_user__mutmut['x_get_optional_current_user__mutmut_5'] = x_get_optional_current_user__mutmut_5 # type: ignore # mutmut generated
mutants_x_get_optional_current_user__mutmut['x_get_optional_current_user__mutmut_6'] = x_get_optional_current_user__mutmut_6 # type: ignore # mutmut generated
mutants_x_get_optional_current_user__mutmut['x_get_optional_current_user__mutmut_7'] = x_get_optional_current_user__mutmut_7 # type: ignore # mutmut generated
mutants_x_get_optional_current_user__mutmut['x_get_optional_current_user__mutmut_8'] = x_get_optional_current_user__mutmut_8 # type: ignore # mutmut generated
mutants_x_get_optional_current_user__mutmut['x_get_optional_current_user__mutmut_9'] = x_get_optional_current_user__mutmut_9 # type: ignore # mutmut generated
mutants_x_get_optional_current_user__mutmut['x_get_optional_current_user__mutmut_10'] = x_get_optional_current_user__mutmut_10 # type: ignore # mutmut generated
mutants_x_get_optional_current_user__mutmut['x_get_optional_current_user__mutmut_11'] = x_get_optional_current_user__mutmut_11 # type: ignore # mutmut generated
mutants_x_get_optional_current_user__mutmut['x_get_optional_current_user__mutmut_12'] = x_get_optional_current_user__mutmut_12 # type: ignore # mutmut generated
mutants_x_get_optional_current_user__mutmut['x_get_optional_current_user__mutmut_13'] = x_get_optional_current_user__mutmut_13 # type: ignore # mutmut generated
mutants_x_get_optional_current_user__mutmut['x_get_optional_current_user__mutmut_14'] = x_get_optional_current_user__mutmut_14 # type: ignore # mutmut generated
mutants_x_get_optional_current_user__mutmut['x_get_optional_current_user__mutmut_15'] = x_get_optional_current_user__mutmut_15 # type: ignore # mutmut generated
mutants_x_get_optional_current_user__mutmut['x_get_optional_current_user__mutmut_16'] = x_get_optional_current_user__mutmut_16 # type: ignore # mutmut generated
mutants_x_get_optional_current_user__mutmut['x_get_optional_current_user__mutmut_17'] = x_get_optional_current_user__mutmut_17 # type: ignore # mutmut generated


async def get_current_user(
    user: Optional[User] = Depends(get_optional_current_user),
) -> User:
    """Enforce authentication requirement."""
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication required",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user


async def get_current_patient(
    current_user: User = Depends(get_current_user),
) -> User:
    """Enforce patient role."""
    if current_user.role not in [UserRole.PATIENT, UserRole.ADMIN]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Patient privilege required",
        )
    return current_user


async def get_current_doctor(
    current_user: User = Depends(get_current_user),
) -> User:
    """Enforce doctor role."""
    if current_user.role not in [UserRole.DOCTOR, UserRole.ADMIN]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Doctor privilege required",
        )
    return current_user


async def get_current_admin(
    current_user: User = Depends(get_current_user),
) -> User:
    """Enforce admin role."""
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Administrator privilege required",
        )
    return current_user
