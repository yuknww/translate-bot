from datetime import datetime
from peewee import *

db = SqliteDatabase("database/database.db")


class BaseModel(Model):
    class Meta:
        database = db


class User(BaseModel):
    created_at = DateField(default=datetime.now())
    user_id = IntegerField(primary_key=True)
    language = CharField(default="en")
    counter = IntegerField(default=0)


class History(BaseModel):
    user_id = ForeignKeyField(User, backref="history")
    date = DateField(default=datetime.now())
    request = TextField()
    response = TextField()


class Favorites(BaseModel):
    user_id = ForeignKeyField(User, backref="favorites")
    created_at = DateField(default=datetime.now())
    source_text = TextField()
    translated_text = TextField()


def create_models():
    db.create_tables(BaseModel.__subclasses__())
