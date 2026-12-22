from datetime import UTC, datetime, timezone

from sqlalchemy import DateTime, func, text, String

from buddy.db.base_class import Base
from sqlalchemy.orm import Mapped, mapped_column

class TimeStamp:
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), default=lambda: datetime.now(UTC))
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), default=lambda: datetime.now(UTC), onupdate=func.now())

class User(Base, TimeStamp):
    __tablename__ = "users"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    mobile: Mapped[str] = mapped_column(String(10), unique=True, nullable=False)
    is_admin: Mapped[bool] = mapped_column(server_default=text("FALSE"), default=False, nullable=False)