from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


USERNAME = "root"
PASSWORD = "ganesha7860"
HOST = "localhost"
PORT = "3306"
DATABASE = "GenAI"

DATABASE_URL = f"mysql+pymysql://{USERNAME}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}"

engine = create_engine(DATABASE_URL, echo=True)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()