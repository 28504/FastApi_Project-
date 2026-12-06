

from fastapi import FastAPI

# Create the FastAPI application
app = FastAPI()

# First API endpoint
@app.get("/")
def home():
    return {"message": "My first API is working!"}


@app.get("/profile")
def get_profile():
    return {"name": "Sumit",
        "role": "Python Developer"
    }

