from pydantic import BaseModel
from fastapi import FastAPI

#Create a FastAPI application that exposes a POST endpoint to multiply two numbers and return the result. Ensure that the input is validated and both a and b should be integers.

app = FastAPI()

class MultiplyRequest(BaseModel):
    a: int
    b: int

@app.post("/multiply")
def multiply(request: MultiplyRequest):
    return {"result": request.a * request.b}

#uvicorn ass1:app --reload