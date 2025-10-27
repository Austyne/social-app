from . import db
from flask_login import UserMixin


followers = db.Table(
    'followers',
    db.Column('follower_id', db.Integer, db.ForeignKey('user.id')),
    db.Column('followed_id', db.Integer, db.ForeignKey('user.id'))
)


class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=False, nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)

    followed = db.relationship(
        'User',
        secondary=followers,
        primaryjoin=(followers.c.follower_id == id),
        secondaryjoin=(followers.c.followed_id == id),
        backref=db.backref('followers', lazy='dynamic'),
        lazy='dynamic'
    )

    def to_dict(self):
        try:
            followers_list = [
                (f.username or f.email or f"id:{f.id}")
                for f in self.followers.all()
            ]
        except Exception:
            followers_list = []

        try:

            following_list = [
                (f.username or f.email or f"id:{f.id}")
                for f in self.followed.all()
            ]
        except Exception:
            following_list = []

        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "followers": followers_list,
            "following": following_list,
        }