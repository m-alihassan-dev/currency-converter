import streamlit as st
import requests

st.set_page_config(page_title="Currency Converter", page_icon="💰")

API_URL = "https://open.er-api.com/v6/latest/{}"

# Fetch Exchange Rates (Cached)
@st.cache_data(ttl=3600)  # Cache for 1 hour
def get_exchange_rates(base_currency):
    try:
        response = requests.get(API_URL.format(base_currency), timeout=5)
        response.raise_for_status()
        data = response.json()

        if data.get("result") == "success":
            return data
        else:
            return None

    except requests.exceptions.RequestException:
        return None

# UI
st.title("💰 Universal Currency Converter")
st.markdown("Convert currencies instantly with real-time exchange rates")

# Initial load
data = get_exchange_rates("USD")

if data is None:
    st.error("⚠️ Unable to fetch exchange rates. Please try again later.")
    st.stop()

currencies = sorted(data["rates"].keys())

amount = st.number_input("Amount", min_value=0.0, value=1.0, step=0.1)

col1, col2 = st.columns(2)

with col1:
    from_currency = st.selectbox("From", currencies, index=currencies.index("USD"))

with col2:
    to_currency = st.selectbox("To", currencies, index=currencies.index("EUR"))

# Conversion Logic
if from_currency and to_currency:

    with st.spinner("Fetching latest rates..."):
        data = get_exchange_rates(from_currency)

    if data:
        rate = data["rates"].get(to_currency)

        if rate:
            converted_amount = amount * rate
            last_updated = data["time_last_update_utc"]

            st.success(f"### {amount:,.2f} {from_currency} = {converted_amount:,.2f} {to_currency}")

            st.info(f"Exchange Rate: 1 {from_currency} = {rate:.4f} {to_currency}")

            st.caption(f"Last Updated: {last_updated}")

        else:
            st.error("Currency not supported.")
    else:
        st.error("⚠️ Failed to fetch exchange data.")