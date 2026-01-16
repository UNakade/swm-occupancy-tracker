import datetime
from typing import List
from sqlalchemy.sql import func
from sqlalchemy import ForeignKey, Index, DateTime
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Pool(Base):
    __tablename__ = "pools"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    external_id: Mapped[int] = mapped_column(unique=True)
    capacity: Mapped[int]
    occupancy: Mapped[List["PoolOccupancy"]] = relationship(back_populates="pool")


class PoolOccupancy(Base):
    __tablename__ = "pool_occupancy"
    id: Mapped[int] = mapped_column(primary_key=True)
    time: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    pool_id: Mapped[int] = mapped_column(ForeignKey("pools.id"))
    occupant_count: Mapped[int]
    pool: Mapped["Pool"] = relationship(back_populates="occupancy")
    __table_args__ = (Index("idx_pool_time", "pool_id", "time"),)

