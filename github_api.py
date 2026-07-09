import requests
REQUEST_TIMEOUT = (3, 10)  # (connect timeout, read timeout)



def fetch_repositories(username, token=None) -> dict:
    """
    This function returns a dict where:
    - "ok" is a boolean indicating success or failure of obtaining the .json of the repositories
    - "data" contains the response data if the request was successful
    - "error_type" is a string indicating the type of error that occurred
    - "error_message" provides details about any error that occurred
    - "status_code" contains the HTTP status code of the response
    """
    return_object = {
        "ok": False,
        "data": None,
        "error_type": None,
        "error_message": None,
        "status_code": None,
    }

    url = f"https://api.github.com/users/{username}/repos"

    headers = {}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    try:

        response = requests.get(url, timeout=REQUEST_TIMEOUT, headers=headers)
        return_object["status_code"] = response.status_code
        if response.status_code == 200: # success status code
            return_object["ok"] = True
            return_object["data"] = response.json()
        else:
            return_object["error_type"] = "http_error"
            return_object["error_message"] = "An HTTP error occurred."

    except requests.exceptions.Timeout:
        return_object["error_type"] = "timeout"
        return_object["error_message"] = "The request timed out."
    except requests.exceptions.RequestException:
        return_object["error_type"] = "request_exception"
        return_object["error_message"] = "An error occurred while making the request."

    return return_object
