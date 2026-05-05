
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from agent.workflow_agent import generate_workflow, refine_workflow

app = FastAPI(title="Business Process Automation Agent")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class WorkflowRequest(BaseModel):
    prompt: str

class ChatRequest(BaseModel):
    workflow: dict
    message: str

@app.post("/generate")
async def generate(req: WorkflowRequest):
    return generate_workflow(req.prompt)

@app.post("/refine")
async def refine(req: ChatRequest):
    return refine_workflow(req.workflow, req.message)

@app.get("/")
async def root():
    return {"message": "Business Process Automation Agent API"}
