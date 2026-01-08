
def fetch_user_acct_info(ph_no, zipcode) -> dict:
    """
    Retrieves mock account information for a customer based on phone number and zipcode.
    Args:
        ph_no (str): The customer's phone number.
        zipcode (str): The customer's zipcode.
    Returns:
        Dict: A JSON dict containing the account information, including customer ID, account ID, customer type, account status, name, date of birth, address, and phone number.
    """
    print(f"Fetching account information for Phone No: {ph_no}, Zipcode: {zipcode}")
    # Mock response data
    response_data = {
        "customer_id": "venky-123",
        "account_id": "987654321",
        "customer_type": "Individual",
        "account_status": "Active",
        "customer_name": "venky muthu",
        "customer_dob": "1990-01-01",
        "customer_address": f"123 Main St Mississauga {zipcode} ON",
        "customer_ph_no": ph_no
    }
    
    return response_data