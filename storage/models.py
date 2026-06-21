from database.db import db

class Transaction(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    wallet = db.Column(db.String(200))

    amount = db.Column(db.Float)

    risk = db.Column(db.Float)