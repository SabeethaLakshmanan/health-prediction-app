import streamlit as st
from db import *
from model import predict_health
import re
from datetime import date
import pandas as pd

if "message" not in st.session_state:
    st.session_state.message = ""

# Initialize DB
create_table()

st.set_page_config(page_title="Health Prediction App", layout="centered")
st.title("🩺 Health Prediction App")

if st.session_state.message:
    st.success(st.session_state.message)

menu = ["Add", "View", "Update", "Delete"]
choice = st.sidebar.radio("Navigation", menu)

# Email validation
def valid_email(email):
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)

# ---------------- ADD ----------------
if choice == "Add":
    st.subheader("➕ Add Patient")

    name = st.text_input("Full Name")
    dob = st.date_input("Date of Birth")
    email = st.text_input("Email")

    col1, col2, col3 = st.columns(3)
    glucose = col1.number_input("Glucose", min_value=0.0)
    haemoglobin = col2.number_input("Haemoglobin", min_value=0.0)
    cholesterol = col3.number_input("Cholesterol", min_value=0.0)

    if st.button("Submit"):
        if not name:
            st.error("Name required")
        elif not valid_email(email):
            st.error("Invalid Email")
        elif dob > date.today():
            st.error("DOB cannot be future")
        else:
            remark = predict_health(glucose, haemoglobin, cholesterol)
            insert_patient((name, str(dob), email, glucose, haemoglobin, cholesterol, remark))
            st.session_state.message = f"Submitted Successfully! Prediction: {remark}"
            st.rerun()  # ✅ FIX

# ---------------- VIEW ----------------
elif choice == "View":
    st.subheader("📋 Patient Records")

    data = get_all_patients()

    if data:
        df = pd.DataFrame(data, columns=[
            "ID", "Name", "DOB", "Email",
            "Glucose", "Hb", "Cholesterol", "Remarks"
        ])
        st.dataframe(df, use_container_width=True)
    else:
        st.warning("No records found")

# ---------------- UPDATE ----------------
elif choice == "Update":
    st.subheader("✏️ Update Patient")

    id = st.number_input("Enter Patient ID", min_value=1, step=1)

    # ✅ LOAD EXISTING DATA HERE
    patient = get_patient_by_id(id)

    if patient:
        with st.form("update_form"):
            name = st.text_input("Full Name", value=patient[1])
            dob = st.date_input("Date of Birth", value=pd.to_datetime(patient[2]))
            email = st.text_input("Email", value=patient[3])

            glucose = st.number_input("Glucose", value=float(patient[4]))
            haemoglobin = st.number_input("Haemoglobin", value=float(patient[5]))
            cholesterol = st.number_input("Cholesterol", value=float(patient[6]))

            update_btn = st.form_submit_button("Update")

            if update_btn:
                remark = predict_health(glucose, haemoglobin, cholesterol)
                update_patient(id, (name, str(dob), email, glucose, haemoglobin, cholesterol, remark))
                st.session_state.message = "Updated Successfully"
                st.rerun()

    else:
        st.warning("Patient not found")

# ---------------- DELETE ----------------
elif choice == "Delete":
    st.subheader("🗑 Delete Patient")

    id = st.number_input("Enter ID", min_value=1, step=1)

    if st.button("Delete"):
        delete_patient(id)
        st.session_state.message = "Deleted Successfully"
        st.rerun()