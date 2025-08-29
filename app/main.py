from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello, this is the Slack app!"}


@app.post("/slack/events")
async def handle_slack_event():
    return {"status": "Callback received"}


@app.get("/slack/oauth")
async def slack_oauth():
    return {"status": "OAuth successful"}
