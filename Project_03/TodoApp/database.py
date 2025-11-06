from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base


SQL_ALCHEMY_DATABASE_URL = 'sqlite:///./todosapp.db'  #PostgreSQL → "postgresql://user:password@localhost/dbname"
#MySQL → "mysql+pymysql://user:password@localhost/dbname"

engine = create_engine(SQL_ALCHEMY_DATABASE_URL,connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()