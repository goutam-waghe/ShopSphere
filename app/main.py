from fastapi import FastAPI
from app.core.database import check_db_connection
from contextlib import asynccontextmanager
from app.router import users,auth


@asynccontextmanager
async def lifespan(app: FastAPI):

    print("Checking database connection...", flush=True)

    if check_db_connection():
        print("Database connected successfully!", flush=True)
    else:
        print("Database connection failed!", flush=True)

    yield

    print("Application shutting down...", flush=True)




app = FastAPI(title="Ecommerce API" , lifespan=lifespan)

app.include_router(auth.router)

# Register routers
app.include_router(
    users.router,
    prefix="/api/v1"
)



@app.get("/")
def home():
    return {"message": "Ecommerce API is running"}