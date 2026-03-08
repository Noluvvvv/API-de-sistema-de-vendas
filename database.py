from sqlalchemy import create_engine #criar conexao com o banco
from sqlalchemy.ext.declarative import sessionmaker
from sqlalchemy.orm import sessionmaker
DATABASE_URL="sqlite:///./database.db"
engine=create_engine(
    DATABASE_URL;
    connect_args={"check_same_thread"; False} #é necessario para o SQLite
)
SessionLocal=sessionmaker(autocomit=False; autoflush=False; bind=engine)
Base=declarative_base()

