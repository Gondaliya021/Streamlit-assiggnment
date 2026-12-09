import pandas as pd
import streamlit as st

st.title("Spandan Fest - Booking Desk")

events = {"Dance Night": 300, "Hackathon": 200, "Quiz League": 100, "Open Mic": 150}

# the bookings list is created only once
if "bookings" not in st.session_state:
    st.session_state["bookings"] = []

with st.sidebar:
    st.header("Booking details")
    name = st.text_input("Visitor name")
    event = st.selectbox("Event", list(events.keys()))
    tickets = st.number_input("Tickets", min_value=1, max_value=10, value=1)
    visitor_type = st.radio("Visitor type", ["Student", "Guest"])
    coupons = st.slider("Food coupons (Rs 40 each)", 0, 5, 0)
    add_clicked = st.button("Add booking")

ticket_amount = events[event] * tickets
discount = ticket_amount * 0.10 if visitor_type == "Student" else 0
coupon_amount = coupons * 40
final_total = ticket_amount - discount + coupon_amount

col1, col2, col3, col4 = st.columns(4)
col1.metric("Ticket amount", "Rs " + str(int(ticket_amount)))
col2.metric("Discount", "Rs " + str(int(discount)))
col3.metric("Coupon amount", "Rs " + str(int(coupon_amount)))
col4.metric("Final total", "Rs " + str(int(final_total)))

if add_clicked and name.strip() != "":
    st.session_state["bookings"].append(
        {"Visitor": name.strip(), "Event": event, "Final total": int(final_total)}
    )

st.subheader("Saved bookings")
bookings = st.session_state["bookings"]
if len(bookings) > 0:
    st.write(pd.DataFrame(bookings))
else:
    st.write("No bookings yet.")

st.write("Number of bookings:", len(bookings))
st.write("Grand total: Rs", sum(b["Final total"] for b in bookings))
