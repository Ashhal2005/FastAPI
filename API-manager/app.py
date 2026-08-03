from fastapi import FastAPI, Path, Query, HTTPException, Body
from pydantic import EmailStr
from fastapi.responses import JSONResponse
from schema import  APIcreate , APIkey , APIUpdate      
import json 

def load_data():
    with open("database.json", "r") as f:
        return json.load(f)

def save_data(data):
    with open("database.json", "w") as f:
        json.dump(data, f)

app = FastAPI()

@app.get("/viewAPIs")
def APIs():
    data = load_data()
    if not data:
        raise HTTPException(status_code=404, detail="There in no API key assigned yet")
    return data

@app.get("/ViewAPI")
def get_API(email : EmailStr = Query(..., description="Enter Your Email")):
    data = load_data()
    for record in data:
        if record["email"] == email:
            return record
    raise HTTPException(status_code=404, detail="Record not Found!!!")

@app.post("/create")
def create_api(api : APIcreate = Body(..., description="Enter Your name, Email and tier.")):
    body = api.model_dump()
    data = load_data()

    for user in data:
        if user["email"] == body["email"]:
            raise HTTPException(status_code=400, detail="Email already Exist")   

    new_api = APIkey (**body)
    api_dict = new_api.model_dump(mode="json")
    data.append(api_dict)
    save_data(data)
    return JSONResponse(status_code=200, content="Added")

@app.delete("/deleteAPI")
def delete(email : EmailStr = Query(..., description="Enter Your Email to delete the API")):
    data = load_data()
    for i, record in enumerate(data):
        if record["email"] == email:
            data.pop(i)
            save_data(data)
            return {"message": "Deleted Successfully!"}
    
@app.put("/UpdateAPI")
def UpdateAPI ( email : EmailStr ,api : APIUpdate = Body(..., description="Enter the details you want to change")):
    data = load_data()
    record = None
    index = None
    for i, value in enumerate(data):
        if value["email"] == email:
            record = value
            index = i
            pass

    if record is None:
        raise HTTPException(status_code=404, detail="Record not found")

    update_api = api.model_dump(exclude_unset=True)
    for keys , values in update_api.items():
        record[keys] = values

    updated_api_key = APIkey (**record)
    data[index] = updated_api_key.model_dump(mode="json")
    save_data(data)
    raise HTTPException(status_code=200, detail= "Updated Successfully")

