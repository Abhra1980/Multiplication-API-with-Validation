from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ValidationError

app = FastAPI(title="Multiplication API", version="1.0.0")

# Request model
class MultiplyRequest(BaseModel):
    a: int
    b: int

# Custom error handler for validation errors
@app.exception_handler(ValidationError)
async def validation_exception_handler(request: Request, exc: ValidationError):
    return JSONResponse(
        status_code=422,
        content={
            "error": "Invalid input. Both 'a' and 'b' must be integers.",
            "details": exc.errors()
        },
    )

@app.post("/multiply")
def multiply(request: MultiplyRequest):
    result = request.a * request.b
    return {"a": request.a, "b": request.b, "result": result}
