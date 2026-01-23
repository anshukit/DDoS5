from fastapi import FastAPI, Request

app = FastAPI()
count = 0

@app.middleware("http")
async def log_requests(request: Request, call_next):
    global count
    count += 1
    print(f"Request #{count} -> {request.url}")
    return await call_next(request)

@app.get("/")
def home():
    return {"status": "OK", "total_requests": count}
