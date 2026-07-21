from pydantic import BaseModel
class Job_Response(BaseModel):
    id:int
    company:str
    role:str
    location:str
    salary:int
    status:str

    ## jo feilds yha pe hongi vhi site pe show hongi so it allows us access to desicde which field to show or hide