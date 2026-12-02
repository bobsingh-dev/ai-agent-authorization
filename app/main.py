from fastapi import FastAPI, Depends

from app.security import User, authenticate, authorize
from app.agent import run_agent

app = FastAPI(
    title="AI Agent Authorization API",
    version="1.0.0",
)


@app.get("/")
def home():
    return {"message": "AI Agent Authorization API"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/agent/{tenant_id}")
async def agent_endpoint(
    tenant_id: str,
    user: User = Depends(authenticate),
):

    authorize(user, tenant_id)

    result = await run_agent(user)

    return {
        "user": user.user_id,
        "tenant": user.tenant_id,
        "response": result,
    }
