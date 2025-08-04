import os
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship


Base = declarative_base()


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    age = Column(Integer)
    email = Column(String, unique=True, index=True)

db_name = "database.db"
DATABASE_URL = "sqlite:///" + db_name

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def init_db():
    Base.metadata.create_all(bind=engine)
    session = SessionLocal()
    users = [
        User(name="peter", age=22, email="peter@example.com"),
        User(name="anna", age=43, email="anna@example.com"),
        User(name="daniel", age=23, email="daniel@example.com")
    ]
    session.add_all(users)
    session.commit()
    session.close()
    print("Datenban wurde erfolgreich mit daten bespielt")


if __name__ == "__main__":
    if not os.path.exists(db_name):
        init_db()
    else:
        print(f"die Datenbank {db_name} existiert bereits")
