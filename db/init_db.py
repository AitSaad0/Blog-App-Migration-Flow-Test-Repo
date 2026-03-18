from db.engine import engine
from db.base import Base
from db.models import User, Post


def init_db():
    Base.metadata.create_all(engine)

if __name__ == "__main__":
    init_db()
    print("Tables created.")