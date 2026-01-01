import os
# import uuid
# from datetime import datetime

from flask import Flask
from flask_migrate import Migrate

# from src.models.base import Schedule, ScheduleState, Pairings, Discipline, TourMember, TourMemberState, Tour, \
#     UserGroupState, UserGroup, Group, Sex, UserType, User


def create_app():
    # App config
    _app = Flask(__name__)
    _app.config['SQLALCHEMY_BINDS']: dict = {
        'user_db': os.getenv('USER_DB'),
        'group_db': os.getenv('GROUP_DB'),
        'schedule_db': os.getenv('SCHEDULE_DB'),
        'tour_db': os.getenv('TOUR_DB'),
        None: "sqlite:///default.db"
    }

    # DB metadata
    from .models.base import db as _db
    _db.init_app(_app)

    # Blueprints
    from .blueprints import user, group
    _app.register_blueprint(user.bp)
    _app.register_blueprint(group.bp)

    # DB init
    with _app.app_context():
        _db.create_all(bind_key=list(_app.config['SQLALCHEMY_BINDS'].keys()))

    # DB migrate
    Migrate(_app, _db, command='migrate')

    return _app, _db

app, db = create_app()
# migrate = Migrate(app, db)

@app.route("/", methods=["POST"])
def hello_world():
    return "<p>Hello, World!</p>"

# l = app.url_map.iter_rules()
# for k in l:
#     print(k, k.endpoint, k.rule, k.methods)
#
# with app.app_context():
#     user1 = User(
#         firstName="John",
#         lastName="Doe",
#         email="johndoe@example.com",
#         birthday=None,
#         type=UserType.GUEST,
#         sex=Sex.MALE,
#         level=1,
#         avatar="avatar.jpeg",
#         settings={"visibleDetails": {"email": True, "birthday": False}},
#         createdAt=datetime.utcnow()
#     )
#
#     # Group
#     group1 = Group(
#         name="Cau long 1",
#         avatar="group_default.jpeg",
#         createdAt=datetime.utcnow()
#     )
#
#     db.session.add_all([user1, group1])
#     db.session.flush()
#
#     user2 = User(
#         firstName="Ran",
#         lastName="Mori",
#         email="ranmori@example.com",
#         type=UserType.ROOKIE,
#         sex=Sex.FEMALE,
#         level=3,
#         avatar="default.jpeg",
#         settings={"visibleDetails": {"email": True}},
#         createdAt=datetime.utcnow()
#     )
#
#     db.session.add(user2)
#     db.session.flush()
#
#     # Tour
#     tour1 = Tour(
#         name="Tour 1",
#         host=user1.id,
#         avatar="tour_default.jpeg",
#         location="HCMC",
#         description="Friendly badminton tour",
#         settings={"levelVisibility": True},
#         startDate=datetime.utcnow(),
#         endDate=datetime.utcnow(),
#         createdAt=datetime.utcnow()
#     )
#
#     # UserGroup
#     user_group1 = UserGroup(
#         user=user1,
#         group=group1,
#         state=UserGroupState.ONBOARD,
#         createdAt=datetime.utcnow()
#     )
#
#     db.session.add_all([user_group1, tour1])
#     db.session.flush()
#
#     # TourMember
#     tour_member1 = TourMember(
#         tour=tour1,
#         member=user2,
#         state=TourMemberState.ONBOARD,
#         createdAt=datetime.utcnow()
#     )
#
#     db.session.add(tour_member1)
#     db.session.flush()
#
#     # Pairings
#     pairing1 = Pairings(
#         tour=tour1,
#         discipline=Discipline.MENS_DOUBLES,
#         round="Quarterfinal",
#         roundOrder=1,
#         pairOrder=1,
#         odd=[tour_member1.id],
#         even=[],
#         result=[],
#         lastUpdate=datetime.utcnow(),
#         createdAt=datetime.utcnow()
#     )
#
#     db.session.add(pairing1)
#     db.session.flush()
#
#     # Schedule
#     schedule1 = Schedule(
#         source=tour1.id,
#         state=ScheduleState.SCHEDULED,
#         associates=[user1.id, tour_member1.id],
#         start=datetime.utcnow(),
#         end=datetime.utcnow(),
#         accepted=[user1.id],
#         rejected=[],
#         createdAt=datetime.utcnow(),
#         frequency="D_" + str(uuid.uuid4())
#     )
#     db.session.add(schedule1)
#     db.session.commit()
#
# with app.app_context():
#     user_group = db.session.query(UserGroup).first()
#     print("GROUP", user_group)
#     print("USER", user_group.user.tours_hosted)
