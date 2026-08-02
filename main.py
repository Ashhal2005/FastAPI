from fastapi import FastAPI, Path, HTTPException, Query
from pydantic import BaseModel, Field
from typing import Annotated
import json

class patient(BaseModel):
    patient_id : Annotated[str, Field(..., description="Enter Patient ID. Format --> PAT-XXXX")]
    first_name : str
    last_name : str
    gender : str
    date_of_birth : str
    blood_group : str
    phone : str
    city : str
    allergies : list[str]
    is_active : bool



def load_data():
    with open ("data.json", "r") as f:
        data = json.load(f)
        return data

app = FastAPI()

@app.get("/patients")
def view_patients():
    data = load_data()
    return data

@app.get("/patients/{pat_id}")
def view_patient(pat_id: str = Path(..., description="The ID of the patient to retrieve -- Example: PAT-XXXX")):
    data = load_data()
    for patient in data:
        if patient["patient_id"] == pat_id:
            return patient

    raise HTTPException(status_code=404, detail=f"Patient with ID {pat_id} not found")

@app.get ("/Sort")
def sort_patients (sortBy: str = Query(...,description="Sort on the basis of gender or city"), order : str = Query("asc", description= "Sort in asc or dsc order")):
    if sortBy not in ["gender", "city"]:
        raise HTTPException (status_code=400, detail=f"Invalid field select from {["gender", "city"]}")

    if order not in ["asc","dsc"]:
        raise HTTPException (status_code=400, detail=f"Invalid Order select from {["asc","desc"]}")

    sortOrder = True if order == "desc" else False
    data = load_data()
    sorted_data = sorted(data, key = lambda pat : pat[f"{sortBy}"], reverse=sortOrder)

    return sorted_data


@app.get ("/active")
def getActPat ():
    data = load_data()
    Active_patients = [ patient for patient in data if patient["is_active"]]
    if not Active_patients:
        raise HTTPException(status_code=404, detail="No active patient found")
    return Active_patients
    



