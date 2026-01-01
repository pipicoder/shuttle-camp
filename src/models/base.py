from sqlalchemy import Column, String, Integer, DateTime, Enum, Text, JSON, CheckConstraint
from flask_sqlalchemy import SQLAlchemy
import enum, uuid

db = SQLAlchemy()
relationship = db.relationship
ForeignKey = db.ForeignKey
Base = db.Model

# --- ENUMS ---
class UserType(enum.Enum):
    GUEST = "GUEST"
    ROOKIE = "ROOKIE"
    ADMIN = "ADMIN"

class Sex(enum.Enum):
    MALE = "MALE"
    FEMALE = "FEMALE"

class TourMemberState(enum.Enum):
    FREEZED = "FREEZED"
    ONBOARD = "ONBOARD"

class UserGroupState(enum.Enum):
    ONBOARD = "ONBOARD"
    FREEZED = "FREEZED"

class Discipline(enum.Enum):
    MENS_DOUBLES = "MENS_DOUBLES"
    WOMENS_DOUBLES = "WOMENS_DOUBLES"
    MENS_SINGLES = "MENS_SINGLES"
    WOMENS_SINGLES = "WOMENS_SINGLES"
    MIXED_DOUBLES = "MIXED_DOUBLES"

class ScheduleState(enum.Enum):
    SCHEDULED = "SCHEDULED"
    STARTED = "STARTED"
    ENDED = "ENDED"

class Frequency(enum.Enum):
    DAILY = "D"
    WEEK = "W"
    BIWEEKLY = "BW"
    MONTHLY = "M"

# --- MODELS ---
class User(Base):
    __tablename__ = "users"
    __bind_key__ = 'user_db'

    id = Column(String, primary_key=True, default=lambda: f"U_{uuid.uuid4()}")
    firstName = Column(String(50), nullable=False)
    lastName = Column(String(50), nullable=False)
    email = Column(String(100), nullable=False, unique=True)
    birthday = Column(DateTime, nullable=True)
    type = Column(Enum(UserType), nullable=False)
    sex = Column(Enum(Sex), nullable=False)
    level = Column(Integer, nullable=False)
    avatar = Column(String, nullable=True)
    settings = Column(JSON, nullable=True)  # visibleDetails dict
    createdAt = Column(DateTime, nullable=False)

    __table_args__ = (
        CheckConstraint("level >= 1 AND level <= 10", name="check_user_level"),
    )

    tours_hosted = relationship("Tour", back_populates="host_user")
    tour_memberships = relationship("TourMember", back_populates="member")
    groups = relationship("UserGroup", back_populates="user")


class Tour(Base):
    __tablename__ = "tours"
    __bind_key__ = "tour_db"

    id = Column(String, primary_key=True, default=lambda: f"T_{uuid.uuid4()}")
    name = Column(String(100), nullable=False)
    host = Column(String, ForeignKey(User.id), nullable=False)
    avatar = Column(String, nullable=True)
    location = Column(String, nullable=True)
    description = Column(Text, nullable=True)
    settings = Column(JSON, nullable=True)  # levelVisibility
    startDate = Column(DateTime, nullable=False)
    endDate = Column(DateTime, nullable=False)
    createdAt = Column(DateTime, nullable=False)

    host_user = relationship("User", back_populates="tours_hosted")
    members = relationship("TourMember", back_populates="tour")
    pairings = relationship("Pairings", back_populates="tour")


class TourMember(Base):
    __tablename__ = "tour_members"
    __bind_key__ = "tour_db"

    id = Column(String, primary_key=True, default=lambda: f"TM_{uuid.uuid4()}")
    tour_id = Column(String, ForeignKey("tours.id"), nullable=False)
    memberId = Column(String, ForeignKey(User.id), nullable=False)
    state = Column(Enum(TourMemberState), nullable=False)
    createdAt = Column(DateTime, nullable=False)

    tour = relationship("Tour", back_populates="members")
    member = relationship("User", back_populates="tour_memberships")


class Group(Base):
    __tablename__ = "groups"
    __bind_key__ = "group_db"

    id = Column(String, primary_key=True, default=lambda: f"G_{uuid.uuid4()}")
    name = Column(String(100), nullable=False)
    avatar = Column(String, nullable=True)
    createdAt = Column(DateTime, nullable=False)

    members = relationship("UserGroup", back_populates="group")


class UserGroup(Base):
    __tablename__ = "user_groups"
    __bind_key__ = "group_db"

    id = Column(String, primary_key=True, default=lambda: f"UG_{uuid.uuid4()}")
    user_id = Column(String, ForeignKey(User.id), nullable=False)
    group_id = Column(String, ForeignKey("groups.id"), nullable=False)
    state = Column(Enum(UserGroupState), nullable=False)
    createdAt = Column(DateTime, nullable=False)

    user = relationship("User", back_populates="groups")
    group = relationship("Group", back_populates="members")


class Pairings(Base):
    __tablename__ = "pairings"
    __bind_key__ = "tour_db"

    id = Column(String, primary_key=True, default=lambda: f"P_{uuid.uuid4()}")
    tour_id = Column(String, ForeignKey("tours.id"), nullable=False)
    discipline = Column(Enum(Discipline), nullable=False)
    round = Column(String, nullable=False)
    roundOrder = Column(Integer, nullable=False)
    pairOrder = Column(Integer, nullable=False)
    odd = Column(JSON, nullable=True)     # list of TM_<uuid>
    even = Column(JSON, nullable=True)    # list of TM_<uuid>
    result = Column(JSON, nullable=True)  # list of TM_<uuid>
    lastUpdate = Column(DateTime, nullable=True)
    createdAt = Column(DateTime, nullable=False)

    __table_args__ = (
        CheckConstraint("roundOrder >= 1", name="check_round_order"),
        CheckConstraint("pairOrder >= 1", name="check_pair_order"),
    )

    tour = relationship("Tour", back_populates="pairings")


class Schedule(Base):
    __tablename__ = "schedules"
    __bind_key__ = "schedule_db"

    id = Column(String, primary_key=True, default=lambda: f"S_{uuid.uuid4()}")
    source = Column(String, nullable=False)  # U_<uuid>, G_<uuid>, T_<uuid>, P_<uuid>
    state = Column(Enum(ScheduleState), nullable=False)
    associates = Column(JSON, nullable=True)  # list of U_<uuid> or TM_<uuid>
    start = Column(DateTime, nullable=False)
    end = Column(DateTime, nullable=False)
    accepted = Column(JSON, nullable=True)
    rejected = Column(JSON, nullable=True)
    createdAt = Column(DateTime, nullable=False)
    frequency = Column(String, nullable=True)  # <D|W|BW|M>_<uuid>