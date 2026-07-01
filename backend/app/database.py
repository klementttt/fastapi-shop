from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from .config import settings

engine = create_engine(  # Соединение с базой данных
    settings.database_url,  # указали путь нашей sqlite бд
    connect_args={"check_same_thread": False},
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) #штамповщик сессий
Base = declarative_base()   

def get_db():
    db = SessionLocal()
    try:
        yield db    #вызов новой сессии
    finally:
        db.close()  #закрытие сессии
        
def init_db():
    Base.metadata.create_all(bind=engine)   # инициализация нашей базы данных
        
