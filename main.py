import streamlit as st
import plotly.express as px
from backend import get_data

st.title("Weather Forecast for the Next Days")
place = st.text_input("Place: ", placeholder="-- Enter Place in English --")
days = st.slider("Forecast Days", min_value=1, max_value=5, step=1, help="Select a number of forecasted days")
option = st.selectbox("Select data to view",
                      ("Temperature", "Sky"))
st.subheader(f"{option} for the next {days} days in {place}")

SKY_IMGS = {
    "Clear": "images/clear.png",
    "Clouds": "images/cloud.png",
    "Rain": "images/rain.png",
    "Snow": "images/snow.png",
}
if place:
    filtered_data = get_data(place, days)
    if filtered_data:
        if option == "Temperature":
            temperatures = [dict["main"]["temp"] for dict in filtered_data]
            print(temperatures)
            dates = [dict["dt_txt"] for dict in filtered_data]
            figure = px.line(x=dates, y=temperatures, labels={"x": "Date", "y": "Temperature (C)"})
            st.plotly_chart(figure)

        if option == "Sky":
            sky_conditions = [dict["weather"][0]["main"] for dict in filtered_data]
            img_paths = [SKY_IMGS[condition] for condition in sky_conditions]
            st.image(img_paths, width=115)
    else:
        st.error("You entered a non-existing place.")