from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from db import SessionLocal, engine
from models import Base, Submission
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

# Create DB tables on startup (simple approach)
Base.metadata.create_all(bind=engine)

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# Prometheus metrics
SUBMISSIONS_TOTAL = Counter('submissions_total', 'Total number of submissions')

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get('/', response_class=HTMLResponse)
def index(request: Request):
    db = next(get_db())
    last5 = db.query(Submission).order_by(Submission.created_at.desc()).limit(5).all()
    return templates.TemplateResponse('index.html', { 'request': request, 'submissions': last5 })

@app.post('/submit')
def submit(text: str = Form(...)):
    db = next(get_db())
    s = Submission(text=text)
    db.add(s)
    db.commit()
    db.refresh(s)
    SUBMISSIONS_TOTAL.inc()
    return RedirectResponse(url='/', status_code=303)

@app.get('/metrics')
def metrics():
    data = generate_latest()
    return HTMLResponse(content=data, media_type=CONTENT_TYPE_LATEST)
