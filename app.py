import streamlit as st
import mysql.connector
import pandas as pd
import plotly.express as px
from datetime import datetime, date

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="Hospital Database Creation & Data Migration",
    layout="wide"
)

# --------------------------------------------------
# DATABASE CONNECTION
# --------------------------------------------------
def get_connection():
    return mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="root",  # 🔴 CHANGE THIS
        database="Sushruta",
        port=3306
    )

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# --------------------------------------------------
# LOGIN PAGE
# --------------------------------------------------
if not st.session_state.logged_in:

    st.title("🏥 Hospital Management System")
    st.subheader("Doctor Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        try:
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute(
                "SELECT USER_NAME FROM doctor_credentials WHERE USER_NAME=%s AND PASSWORD=%s",
                (username, password)
            )

            if cursor.fetchone():
                st.session_state.logged_in = True
                st.session_state.username = username
                st.session_state.password = password
                st.success("Login Successful ✅")
                st.rerun()
            else:
                st.error("Invalid username or password ❌")

        except Exception as e:
            st.error(e)

# --------------------------------------------------
# MAIN APPLICATION
# --------------------------------------------------
else:
    st.sidebar.title("📌 Navigation")
    menu = st.sidebar.radio(
        "Go to",
        [
            "Dashboard",
            "Book Appointment",
            "View Appointments",
            "Patient Records",
            "Revenue Report",
            "Logout"
        ]
    )

    conn = get_connection()

    # --------------------------------------------------
    # DASHBOARD (INTERACTIVE)
    # --------------------------------------------------
    if menu == "Dashboard":
        st.title("📊 Hospital Dashboard")

        col1, col2, col3 = st.columns(3)

        dept_count = pd.read_sql("SELECT COUNT(*) c FROM departments", conn).iloc[0, 0]
        doc_count = pd.read_sql("SELECT COUNT(*) c FROM doctors", conn).iloc[0, 0]
        pat_count = pd.read_sql("SELECT COUNT(*) c FROM patients", conn).iloc[0, 0]

        col1.metric("Departments", dept_count)
        col2.metric("Doctors", doc_count)
        col3.metric("Patients", pat_count)

        st.divider()

        col4, col5 = st.columns(2)

        gender_df = pd.read_sql(
            "SELECT Gender, COUNT(*) AS Count FROM patients GROUP BY Gender",
            conn
        )
        col4.subheader("Patients by Gender")
        col4.bar_chart(gender_df.set_index("Gender"))

        dept_doc_df = pd.read_sql("""
            SELECT d.name AS Department, COUNT(*) AS Doctors
            FROM doctors doc
            JOIN departments d ON doc.departmentid = d.departmentid
            GROUP BY d.departmentid
        """, conn)
        col5.subheader("Doctors per Department")
        col5.bar_chart(dept_doc_df.set_index("Department"))

    # --------------------------------------------------
    # BOOK APPOINTMENT (INTERACTIVE)
    # --------------------------------------------------
    elif menu == "Book Appointment":
        st.title("📅 Book Appointment")

        patients_df = pd.read_sql("SELECT patientid, name FROM patients", conn)
        doctors_df = pd.read_sql("SELECT doctorid, name FROM doctors", conn)

        col1, col2 = st.columns(2)

        patient_name = col1.selectbox("Select Patient", patients_df["name"])
        doctor_name = col2.selectbox("Select Doctor", doctors_df["name"])

        appt_time = st.datetime_input(
            "Appointment Date & Time",
            min_value=datetime.now()
        )

        if st.button("Book Appointment"):
            try:
                pid = int(
                    patients_df.loc[
                        patients_df["name"] == patient_name, "patientid"
                    ].iloc[0]
                )
                did = int(
                    doctors_df.loc[
                        doctors_df["name"] == doctor_name, "doctorid"
                    ].iloc[0]
                )

                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO appointments
                    (patientid, doctorid, appointmenttime, status)
                    VALUES (%s, %s, %s, 'Scheduled')
                """, (pid, did, appt_time))

                conn.commit()
                st.success("Appointment booked successfully ✅")

            except Exception as e:
                st.error(e)

        st.divider()
        st.subheader("Upcoming Appointments for Selected Patient")

        upcoming = pd.read_sql("""
            SELECT A.appointmenttime, D.name AS Doctor, A.status
            FROM appointments A
            JOIN doctors D ON A.doctorid = D.doctorid
            JOIN patients P ON A.patientid = P.patientid
            WHERE P.name=%s AND A.appointmenttime >= NOW()
            ORDER BY A.appointmenttime
        """, conn, params=(patient_name,))

        st.dataframe(upcoming)

    # --------------------------------------------------
    # VIEW APPOINTMENTS (FILTERABLE)
    # --------------------------------------------------
    elif menu == "View Appointments":
        st.title("📄 View Appointments")

        doctors_df = pd.read_sql("SELECT name FROM doctors", conn)
        doctor_list = ["All"] + doctors_df["name"].tolist()

        col1, col2, col3 = st.columns(3)

        selected_doctor = col1.selectbox("Doctor", doctor_list)
        start_date = col2.date_input("From", date(2025, 1, 1))
        end_date = col3.date_input("To", date.today())

        query = """
        SELECT A.appointmentid, P.name AS Patient, D.name AS Doctor,
               A.appointmenttime, A.status
        FROM appointments A
        JOIN patients P ON A.patientid = P.patientid
        JOIN doctors D ON A.doctorid = D.doctorid
        WHERE DATE(A.appointmenttime) BETWEEN %s AND %s
        """
        params = [start_date, end_date]

        if selected_doctor != "All":
            query += " AND D.name=%s"
            params.append(selected_doctor)

        df = pd.read_sql(query, conn, params=params)
        st.dataframe(df)

    # --------------------------------------------------
    # PATIENT RECORDS (ROLE BASED – PROCEDURE)
    # --------------------------------------------------
    elif menu == "Patient Records":
        st.title("🧑‍⚕️ Patient Records (Role Based Access)")

        cursor = conn.cursor()
        cursor.callproc(
            "VIEW_DOCTOR_DATA",
            [st.session_state.username, st.session_state.password]
        )

        for result in cursor.stored_results():
            df = pd.DataFrame(
                result.fetchall(),
                columns=result.column_names
            )

        st.dataframe(df)

    # --------------------------------------------------
    # REVENUE REPORT (INTERACTIVE)
    # --------------------------------------------------
    elif menu == "Revenue Report":
        st.title("💰 Monthly Revenue Report")

        col1, col2 = st.columns(2)
        year = col1.number_input("Year", value=2025)
        month = col2.selectbox("Month", list(range(1, 13)))

        cursor = conn.cursor()
        cursor.callproc("SP_MONTHLYREVENUE", [year, month])

        for result in cursor.stored_results():
            df = pd.DataFrame(
                result.fetchall(),
                columns=result.column_names
            )

        if not df.empty:
            fig = px.bar(
                df,
                x="DEPARTMENT",
                y="TOTAL_REVENUE",
                color="TOTAL_REVENUE",
                title=f"Revenue for {month}/{year}"
            )
            st.plotly_chart(fig, use_container_width=True)
            st.dataframe(df)
        else:
            st.info("No revenue data for selected month")

    # --------------------------------------------------
    # LOGOUT
    # --------------------------------------------------
    elif menu == "Logout":
        st.session_state.clear()
        st.success("Logged out successfully")
        st.rerun()
