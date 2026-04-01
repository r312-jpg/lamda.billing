import streamlit as st

def billing_equation(offer=0):
    return lambda t_mrp: t_mrp - (t_mrp * offer / 100)

st.title("🧾 Supermarket Billing System")

# ---------------- MANAGER LOGIN ---------------- #

m_userid = "manager@123"
m_pwd = "manager@1122"

st.header("Manager Login")

userid_manager = st.text_input(
    "Dear Manager, Please enter your userid:",
    key="manager_user"
)

pwd_manager = st.text_input(
    "Please enter your password:",
    type="password",
    key="manager_pwd"
)

offer = 0

if userid_manager and pwd_manager:
    if userid_manager == m_userid and m_pwd == pwd_manager:
        offer = st.number_input(
            "Hi Manager, please enter offer value for today:",
            min_value=0.0,
            max_value=100.0,
            step=1.0,
            key="offer_value"
        )
        final_billing_equation = billing_equation(offer)
        st.success("Manager login successful")
    else:
        st.error("wrong userid or password, try again .....")
        final_billing_equation = billing_equation()
else:
    final_billing_equation = billing_equation()


# ---------------- CASHIER LOGIN ---------------- #

st.header("Cashier Login")

c_userid = "cashier@123"
c_pwd = "cashier@1122"

userid_cashier = st.text_input(
    "Dear cashier, Please enter your userid:",
    key="cashier_user"
)

pwd_cashier = st.text_input(
    "Please enter your password:",
    type="password",
    key="cashier_pwd"
)

if userid_cashier and pwd_cashier:

    if c_userid == userid_cashier and c_pwd == pwd_cashier:

        st.success("Cashier login successful")

        if "total_mrp" not in st.session_state:
            st.session_state.total_mrp = 0

        price = st.number_input(
            "Please enter product price:",
            min_value=0.0,
            key="price_input"
        )

        quantity = st.number_input(
            "Please enter quantity:",
            min_value=1,
            key="qty_input"
        )

        if st.button("Add Product", key="add_product"):
            st.session_state.total_mrp += price * quantity
            st.write("Current Total MRP:", st.session_state.total_mrp)

        if st.button("Stop Billing", key="stop_billing"):
            TAP = final_billing_equation(st.session_state.total_mrp)
            st.success(f"Dear customer, your total amount payable is {TAP}")

    else:
        st.error("billing can not be started without login...")