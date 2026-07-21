from fastapi import FastAPI ,Request
from db import SessionLocal
from models import Job
from schema.schemas import Job_Response
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
app = FastAPI()

templates=Jinja2Templates(directory="templates")


@app.get("/" , response_class=HTMLResponse)
def home(request:Request):
    db=SessionLocal()
    total_jobs = db.query(Job).count()

    applied_jobs = db.query(Job).filter(Job.status == "Applied").count()

    interview_jobs = db.query(Job).filter(Job.status == "Interview").count()

    offer_jobs = db.query(Job).filter(Job.status == "Offer").count()
    rejected_jobs = db.query(Job).filter(Job.status == "Rejected").count()
    

    
    return templates.TemplateResponse(
    request=request,
    name="index.html",
    context={
    "Total_jobs": total_jobs,
    "Applied_jobs":applied_jobs,
    "Interview":interview_jobs,
    "Offer":offer_jobs,
    "Rejected":rejected_jobs,
    
    }
)
@app.get("/jobs", response_class=HTMLResponse)
def get_jobs_page(request: Request):
    db = SessionLocal()
    try:
        jobs = db.query(Job).all()
        return templates.TemplateResponse(
            request=request,
            name="jobs.html",  
            context={
                "request": request,
                "jobs": jobs 
            }
        )
    finally:
        db.close()
@app.post("/add_job" )
async def add_job(request:Request):
    form = await request.form()


    company=form.get("company")
    role= form.get("role")
    location = form.get("location")
    salary = form.get("salary")
    status = form.get("status")
    job=Job(
        company=company,
        role=role,
        location=location,
        salary=salary,
        status=status
    )
    db=SessionLocal()
    db.add(job)
    db.commit()
    return {"message": "added successfully"}

@app.get("/add_job", response_class=HTMLResponse)
def add_job_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="add_job.html" ## to reflect the add_job html page
    )




## to insert message
# @app.get("/")
# def home():
#     db = SessionLocal()

#     try:
#         job = Job(
#             company="Microsoft",
#             role="SDE",
#             location="Delhi",
#             salary=2345,
#             status="Applied"
#         )

#         db.add(job)
#         db.commit()

#         return {"message": "Inserted successfully"}

#     except Exception as e:
#         db.rollback()
#         return {"error": str(e)}

#     finally:
#         db.close()

