#install streamlit 
# to execute on systems : streamlit run Health_Form.py

import streamlit as st
from datetime import date

st.title("USER INFORMATION FORM")

# Store all values
form_values = {
    "name": None,
    "age": None,
    "height": None,
    "weight": None,
    "gender": None,
    "BMI": None,
    "BMR": None,
    "TDEE": None,
    "IBW": None
}

with st.form("user_info_form"):


#Nmae
    form_values["name"] = st.text_input("Enter your Name")

    # DOB
    dob = st.date_input(
        "Enter your DOB",
        min_value=date(1900, 1, 1),
        max_value=date.today()
    )

    # Height
    form_values["height"] = st.number_input("Enter your Height (cm)",min_value=0.0)

    # Weight
    form_values["weight"] = st.number_input("Enter your Weight (kg)",min_value=0.0)

    # gender
    form_values["gender"] = st.selectbox("Gender",["Male", "Female"])

    # activity factor
    activity = st.selectbox(
        "Activity Level",
        [
            "Sedentary",
            "Lightly Active",
            "Moderately Active",
            "Very Active",
            "Extra Active"
        ]
    )

    activity_factor = {
        "Sedentary": 1.2,
        "Lightly Active": 1.375,
        "Moderately Active": 1.55,
        "Very Active": 1.725,
        "Extra Active": 1.9
    }

    submit = st.form_submit_button("Submit")


if submit:

    # -------- Validation --------
    if (
        form_values["name"] == ""
        or form_values["height"] <= 0
        or form_values["weight"] <= 0
    ):
        st.warning("Please fill the entire form correctly.")

    else:

        # AGE
        today = date.today()

        form_values["age"] = (today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
        )

        # BMI
        height_m = form_values["height"] / 100

        form_values["BMI"] = (form_values["weight"] /(height_m ** 2)
        )

        # BMR
        if form_values["gender"] == "Male":

            form_values["BMR"] = (
                10 * form_values["weight"]
                + 6.25 * form_values["height"]
                - 5 * form_values["age"]
                + 5
            )

        else:

            form_values["BMR"] = (10 * form_values["weight"] + 6.25 * form_values["height"] - 5 * form_values["age"] - 161)

        # TDEE 
        form_values["TDEE"] = (form_values["BMR"] * activity_factor[activity])

        # IBW
        height_inches = form_values["height"] / 2.54

        if form_values["gender"] == "Male":

            form_values["IBW"] = (50 + 2.3 * (height_inches - 60))

        else:
            form_values["IBW"] = ( 45.5 + 2.3 * (height_inches - 60))

        st.balloons()
        st.subheader("User Information")

        for key, value in form_values.items():

            if isinstance(value, float):
                st.write(f"**{key} :** {value:.2f}")

            else:
                st.write(f"**{key} :** {value}")
        description = """
                        BMI (Body Mass Index)

                            Reference Range:
                            • Below 18.5 : Underweight
                            • 18.5 - 24.9 : Healthy Weight
                            • 25.0 - 29.9 : Overweight
                            • 30.0 and above : Obesity

                            Compare your BMI with the ranges above to understand where you fall.


                        BMR (Basal Metabolic Rate)

                            BMR is the number of calories your body needs each day to perform 
                            essential functions such as breathing and circulation while at complete
                            rest. It represents your body's minimum daily energy requirement.

                        TDEE (Total Daily Energy Expenditure)

                            TDEE is the estimated number of calories you burn in a typical day, 
                            including your daily activities and exercise.

                            • Eating around your TDEE helps maintain your current weight.
                            • Eating below your TDEE may support weight loss.
                            • Eating above your TDEE may support weight gain."""
        st.code(description)
