

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-ad467383c36b4ee4951696f32d0d5bd3-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzU2NTcxODEsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ2ZDZhLTQzMDEtNzU2ZS1hNzcyLTI3NjU5OGNmMzQyZCJdfSwicnciOnsibnMiOlsiMDE5ZDZkNmEtNDMwMS03NTZlLWE3NzItMjc2NTk4Y2YzNDJkIl19fSwicmlkIjoiMWJiMjVhZmEtMDQ4ZC00ZmExLWJjMGQtY2UxN2RjMGY4NTM0In0.HqxKfnuTAs_pJ8ICr67oethl4NBan3qKvdEXurWKiLVZ2YCCPJi-MAiVGEHKOZHMrzXr7xTz6GY76jtT-HYZBw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

