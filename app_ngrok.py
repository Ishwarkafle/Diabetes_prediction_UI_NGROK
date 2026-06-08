from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import json
from fastapi.middleware.cors import CORSMiddleware
import nest_asyncio
from pyngrok import ngrok
import uvicorn



app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class model_input(BaseModel):
    Pregnancies: int
    Glucose: int
    BloodPressure: int
    SkinThickness: int
    Insulin: int
    BMI: float
    DiabetesPedigreeFunction: float
    Age: int


# loading the saved model
diabetes_model = pickle.load(open('diabetes_model.sav', 'rb'))


@app.post('/diabetes_prediction')
def diabetes_pred(input_parameter: model_input):

    input_data = input_parameter.json()
    input_dictionary = json.loads(input_data)

    preg = input_dictionary['Pregnancies']
    glu = input_dictionary['Glucose']
    bp = input_dictionary['BloodPressure']
    skin = input_dictionary['SkinThickness']
    ins = input_dictionary['Insulin']
    bmi = input_dictionary['BMI']
    dpf = input_dictionary['DiabetesPedigreeFunction']
    age = input_dictionary['Age']

    input_list = [preg, glu, bp, skin, ins, bmi, dpf, age]

    prediction = diabetes_model.predict([input_list])

    # 0 ---> Non Diabetes
    # 1 ---> Diabetic

    # if prediction[0] == 0:
    #     return {"prediction": "The person is not diabetic"}
    # else:
    #     return {"prediction": "The person is diabetic"}

    if prediction[0] == 0:
        return {"prediction": "The person is not diabetic"}
    else:
        return {"prediction": "The person is diabetic"}
    

ngrok_tunnel=ngrok.connect(8000)
print("public URL:",ngrok_tunnel.public_url)
nest_asyncio.apply()
uvicorn.run(app,port=8000)