# Currency Converter

A simple and efficient currency converter application built with Streamlit and Python. This app allows users to convert between different currencies using real-time exchange rates.

## Features

- **Real-time Exchange Rates:** Fetches the latest exchange rates from a reliable API.
- **Support for Multiple Currencies:** Convert between a wide range of global currencies.
- **User-Friendly Interface:** Clean and intuitive design for easy navigation and usage.
- **Cached Data:**  Optimizes performance by caching exchange rates for 1 hour.

## Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

## Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/m-alihassan-dev/currency-converter.git
    cd currency-converter
    ```

2.  **Create a virtual environment (optional but recommended):**

    ```bash
    python -m venv venv
    # On Windows:
    .\venv\Scripts\activate
    # On macOS/Linux:
    source venv/bin/activate
    ```

3.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

## Usage

1.  **Run the Streamlit app:**

    ```bash
    streamlit run app.py
    ```

2.  **Open your browser:**
    The app should automatically open in your default web browser. If not, navigate to the URL provided in the terminal (usually `http://localhost:8501`).

3.  **Convert Currencies:**
    - Enter the amount you want to convert.
    - Select the source currency ("From").
    - Select the target currency ("To").
    - The converted amount and the current exchange rate will be displayed.

## Technologies Used

- [Streamlit](https://streamlit.io/) - For building the web application.
- [Requests](https://pypi.org/project/requests/) - For making HTTP requests to the exchange rate API.
- [Open Exchange Rates API](https://www.exchangerate-api.com/) (or similar open API used in `app.py`)
