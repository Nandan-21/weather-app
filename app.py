import requests
import streamlit as st 
from dotenv import load_dotenv
import os #Operating System related functions will be loaded ( already in python but still) 

load_dotenv()

st.set_page_config(page_title='Vatavaran❄️ : The Weather App')
API_KEY = os.getenv('WEATHER_API_KEY')

st.title("WEATHER APP🌦️")
st.write('Enter the city name and click the button to fetch weather data')
city = st.text_input('Enter the City name').strip()
API_URL = "https://api.openweathermap.org/data/2.5/weather"
if st.button('Fetch weather data'):
    if not city:
        st.warning('Please enter a city name.')
    elif not API_KEY:
        st.error('API key is missing. Please set WEATHER_API_KEY in .env.')
    else:
        try:
            response = requests.get(
                API_URL,
                params={"q": f"{city},IN", "appid": API_KEY, "units": "metric"},
                timeout=10,
            )
        except requests.RequestException as exc:
            st.error(f'Failed to reach weather service: {exc}')
        else:
            if response.status_code == 200:
                data = response.json()
                st.success('Weather data fetched successfully !')
# MVP : Minimum Viable Product.
#Extract the data from dictonary


########---DAY:4---########

# fetch the Weather details in variables : all these values are extracted from api :
# https://api.openweathermap.org/data/2.5/weather?q=Ahmedabad,IN&appid=<YOUR_API_KEY>&units=metric

#using nested dictonary concept (dictonary within the dictonary)
                temperature = data['main']['temp']
                humidity = data['main']['humidity']
                wind_speed = data['wind']['speed']
                name = data['name']
                country = data['sys']['country']

#using list which have one dictonary at 0 index as element like this : [{}]
                weather = data['weather'][0]['main']

#Static display with the help of metric special function 
    # st.metric('Temperature', f'{temperature}°C')
    # st.metric('Humidity', f'{humidity}%')
    # st.metric('windspeed', f'{wind_speed}m/s')
    # st.metric('Weather', f'{weather}')

# We can display in Row also instead of column it will save lot of space : Tell streamlit that I want 1 row 4 column 
#                                                                          and in each cell I want to display 1 metric
    # col1, col2, col3, col4 = st.columns(4)
    # col1.metric('Temperature', f'🌡️{temperature}°C')
    # col2.metric('Humidity', f'💦{humidity}%')
    # col3.metric('windspeed', f'🍃{wind_speed}m/s') # windspeed is not displayed properly it is showing like 2.03.. 
    # col4.metric('Weather', f'🌤️{weather}')


## To solve the issue with not showing proper unit of windspeed we will create 2❌2 metric
## I want to display City and Country Name also 

                st.subheader(f'Weather for : {name}, {country}')

                col1, col2 = st.columns(2)
                col3, col4 = st.columns(2)
                col1.metric('Temperature', f'🌡️{temperature}°C')
                col2.metric('Humidity', f'💦{humidity}%')
                col3.metric('windspeed', f'🍃{wind_speed}m/s') 
                col4.metric('Weather', f'🌤️{weather}')

            elif response.status_code == 401:
                st.error('Invalid API key. Please check WEATHER_API_KEY in .env.')
            else:
                st.error('Invalid City Name ')

 # Without giving input if user fetch the data
 # KeyError: 'main' File "C:\Users\nanda\Downloads\Phase_1\weather_app\app.py", line 25, in <module>
    #temperature = data['main']['temp']             ~~~~^^^^^^^^

# Way : -> check the chebox lenght if 0 then display that nothing is entered 
# status code : 200 -> working perfectly 
    
# Implementation : if respose code == 200 then properly working , else Error Message ( success message : green , alert : red , problem : yellow )


# API key should be seceret : It should not be public for security purpose
# To hide this key : environment variable 
# BASIC checking just for knowledge
#1....
# First cut the API key 
# Store in other variable like this : API_KEY = '<YOUR_API_KEY>'
# Line no. 5->API_KEY = '<YOUR_API_KEY>'
# Line no. 9->API_URL = f"https://api.openweathermap.org/data/2.5/weather?q={city},IN&appid={API_KEY}&units=metric"

#2...
#CREATE :- .env -> it will hide and secure all secerates of project \
# install library so that it can help to fetch env file api key : pip install python-dotenv
# Import the library : from dotenv import load_dotenv -> instead of loading whole library, It will only import load_dotenv

# import : imports the whole library
# from : helps us to import only necessary things -> saves ram and fater functioning 


# famous interview Question : Which folder/file has maximum size ? -> the folder which has all modules/environments [ex. node modules]

#### Create requirements.txt -> Terminal-> pip list-> pip freeze >(redirect operator) requirements.txt 
# version no. is necessary because after 1 year if you dont gave the version no. it will directly take recent/upadted version 
# and it might not be compatable to your project


#.gitignore -> which files should be ignored by git while pushing 
# .env, .myenv/ ( / indicates the folder )


# Difference between : Git and Github



# github :
# git init (for connection) -> git remote add origin ink(for connecting repo) -> git add . ( files added into stagging area)
# git commit(current snapshot) -m  'message' -> git push origin main



# Deployment : streamlit own cloud 
