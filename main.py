from fastmcp import FastMCP
from tools.xfinity_api import fetch_user_acct_info

mcp = FastMCP("mcp_server_xfinity_apis")

@mcp.tool()
def get_account_information(ph_no, zipcode)-> dict:
    """
    Retrieves mock account information for a customer based on phone number and zipcode.
    Args:
        ph_no (str): The customer's phone number.
        zipcode (str): The customer's zipcode.
    Returns:
        Dict: A JSON dict containing the account information, including customer ID, account ID, customer type, account status, name, date of birth, address, and phone number.
    """
    print(f"Fetching account information for Phone No: {ph_no}, Zipcode: {zipcode}")
    response_data = fetch_user_acct_info(ph_no, zipcode)

    # Create a JSON response
    response = {
        "status": "success",
        "data": response_data
    }
    
    return response   

if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8080, path="/xfinity_api_mcp")