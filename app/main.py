from fastapi import FastAPI

from app.schemas.request import ChatRequest

app = FastAPI(
	title = "CouponOps Agent",
	description = "AI-powered coupon operation assistant",
	version = "0.1.0"
)

@app.get("/health")
def health_check():
	return{
		"status": "ok",
		"message": "CouponOps Agent is running"
	}

@app.post("/chat")
def chat(request: ChatRequest):
	return {
		"user_id": request.user_id,
		"session_id": request.session_id,
		"message": request.message,
		"status": "received"
	}
