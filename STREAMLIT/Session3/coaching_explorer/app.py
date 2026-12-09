import pandas as pd
import streamlit as st

st.title("Coaching Class Explorer")

uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    # stop if the file is the wrong one
    required = ["batch", "attendance_pct", "fees_paid"]
    missing = set(required) - set(df.columns)
    if missing:
        st.error("Missing columns: " + ", ".join(sorted(missing)))
        st.stop()

    rows = st.number_input("Rows to show", min_value=5, max_value=50, value=10)
    st.write(df.head(rows))
    st.write("Rows:", df.shape[0], "| Columns:", df.shape[1])

    st.subheader("Filters")
    batch = st.selectbox("Batch", ["All", "Morning", "Evening", "Weekend"])
    min_attendance = st.slider("Minimum attendance %", 50, 100, 50)
    fees = st.radio("Fees paid", ["All", "Yes", "No"], horizontal=True)

    mask = df["attendance_pct"] >= min_attendance
    if batch != "All":
        mask = mask & (df["batch"] == batch)
    if fees != "All":
        mask = mask & (df["fees_paid"] == fees)

    filtered = df.loc[mask]
    st.write(filtered)
    st.write("Showing " + str(len(filtered)) + " of " + str(len(df)) + " students")
else:
    st.info("Please upload a CSV file to start.")
