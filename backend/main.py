from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

app = FastAPI(title="AI English Tutor - Backend")

# Import routers lazily and tolerate optional dependency errors during smoke tests
def safe_import(name: str):
	try:
		module = __import__(f"routers.{name}", fromlist=["*"])
		return getattr(module, "router")
	except Exception as e:
		# Log import issues; in production the imports should succeed
		print(f"Warning: failed to import router '{name}': {e}")
		return None


app.add_middleware(
	CORSMiddleware,
	allow_origins=["http://localhost:3000"],
	allow_credentials=True,
	allow_methods=["*"],
	allow_headers=["*"],
)


for rname, prefix in [("auth", "/api/auth"), ("speech", "/api/speech"), ("tutor", "/api/tutor"), ("realtime", "/api/realtime"), ("onboarding", "/api/onboarding")]:
	router = safe_import(rname)
	if router is not None:
		app.include_router(router, prefix=prefix)


@app.get("/")
def root():
	return {"message": "AI English Tutor backend running"}


if __name__ == '__main__':
	uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)