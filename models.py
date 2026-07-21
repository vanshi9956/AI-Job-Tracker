from db import Base , engine
from sqlalchemy import Column , Integer , String

class Job(Base):
    __tablename__="jobs"
    id=Column(Integer , primary_key=True)
    company=Column(String(50))
    role = Column(String(100))
    location = Column(String(50))
    salary = Column(Integer)
    status = Column(String(50))


Base.metadata.create_all(bind=engine)