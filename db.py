from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL=("mysql+pymysql://2ur9vNd287kZhK9.root:password@gateway01.ap-southeast-1.prod.aws.tidbcloud.com:4000/job_tracker?ssl_ca=D:\Downloads\isrgrootx1.pem&ssl_verify_cert=true&ssl_verify_identity=true")

engine=create_engine(
    DATABASE_URL,
    pool_pre_ping=True, ## check if connection is done or not
    connect_args={
        "ssl":{
            "ssl": True ## secure connection bnane ko bolre hai
        }
    }


)
SessionLocal=sessionmaker(bind=engine) ## means we can connect with databse using this in our app
Base=declarative_base()


## base is used to create tables in database

# Base	Parent class for all database models
# Job(Base)	A database table definition
# Base.metadata	Information about all tables
# Base.metadata.create_all()	Creates all tables in the database
