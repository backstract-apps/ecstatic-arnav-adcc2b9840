

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-fdc7fc10946142509d4675db27bfd567-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY1OTgyNjYsInAiOnsicm9hIjp7Im5zIjpbImZlZGI3OWZhLWRlOWQtNGVlZi04MWU2LTg2ZTQzMmQ4ZDIxNyJdfSwicnciOnsibnMiOlsiZmVkYjc5ZmEtZGU5ZC00ZWVmLTgxZTYtODZlNDMyZDhkMjE3Il19fSwicmlkIjoiN2U3OGJkNmYtYzNjYy00ZDc2LWE0NDktZjEzOTVlNjU4MDk0In0.nzMfwpDv0kJsbq0aqsL35KsoHSRKLbJcv6ycCgvPY_h2uJ4K4ydNnioZxEptLmuuRqPUYVYYV80ykhU6mLzQBQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

