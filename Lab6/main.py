import uvicorn
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}
@app.get("/food")
async def food():
    return [
        {"id": 1, "name": "Apple"},
        {"id": 2, "name": "Banana"}
    ]

@app.get("/cars")
async def get_cars():
    return [
        {
            "id": "1",
            "marka": "chefrolet",
            "rocznik": "1968"
        },
        {
            "id": "2",
            "marka": "mercedes",
            "rocznik": "2000"
        },
        {
            "id": "3",
            "marka": "VW",
            "rocznik": "2025"
        },
    ]

@app.get("/people")
async def get_people():
    return [
        {
            "pesel": "0000001",
            "imie": "jan",
            "nazwisko": "kowalski"
        },
        {
            "pesel": "0000002",
            "imie": "anna",
            "nazwisko": "nowak"
        }
    ]

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)