from fastapi import FastAPI
from dotenv import load_dotenv
load_dotenv()

app = FastAPI(title="Cortex Support")

@app.get("/")
def get_name():
    return {"status":"Ok", "Message":"Working As Expected"}