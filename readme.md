Multiplication API with Validation
Objective:
Create a FastAPI application that exposes a POST endpoint to multiply two numbers and return the result. Ensure that the input is validated and both a and b should be integers.
Instructions:
1.	Create a FastAPI application:
o	Define a POST endpoint at /multiply to accept two numbers, a and b.
o	Validate that both a and b are integers using Pydantic models.
2.	Test the API using:
o	Postman (send JSON body with a and b).
o	curl to test the endpoint with JSON data.
o	Python requests for programmatic testing.
3.	Bonus: Return an error message if the input values are not integers.



# FastAPI Multiplication API

This is a simple **FastAPI** application that exposes a **POST** endpoint to multiply two numbers.  
It uses **Pydantic** for input validation to ensure that both `a` and `b` are integers.

---

## 📌 Requirements

- Python 3.10+
- FastAPI
- Uvicorn (for running the API)

Install dependencies:

```bash
pip install fastapi uvicorn
📂 Project Structure
bash
Copy
Edit
.
├── ass1.py        # FastAPI application code
└── README.md      # Project documentation
▶️ How to Run
Start the FastAPI server:

bash
Copy
Edit
uvicorn ass1:app --reload
Access the API docs:

Swagger UI: http://127.0.0.1:8000/docs

ReDoc: http://127.0.0.1:8000/redoc

📡 API Endpoint
POST /multiply
Description:
Multiplies two integers and returns the result.