import os
import requests
from dotenv import load_dotenv

load_dotenv()


def get_aws_token():
    print("🔐 Authenticating with ePlant AWS Cognito...")

    username = os.getenv("EPLANT_USERNAME")
    password = os.getenv("EPLANT_PASSWORD")
    client_id = os.getenv("EPLANT_CLIENT_ID")
    print(username)
    print("------------------------")

    login_payload = {
        "AuthParameters": {
            "USERNAME": username,
            "PASSWORD": password
        },
        "AuthFlow": "USER_PASSWORD_AUTH",
        "ClientId": client_id
    }

    auth_headers = {
        "X-Amz-Target": "AWSCognitoIdentityProviderService.InitiateAuth",
        "Content-Type": "application/x-amz-json-1.1"
    }

    auth_url = "https://cognito-idp.us-west-2.amazonaws.com"

    try:
        r = requests.post(auth_url, json=login_payload, headers=auth_headers)

        if r.status_code != 200:
            print(f"❌ AWS Rejected Login (Status {r.status_code}): {r.text}")
            return None

        auth_result = r.json().get("AuthenticationResult", {})
        token = auth_result.get("IdToken") or auth_result.get("AccessToken")

        if token:
            print("✅ Successfully acquired Bearer Token!")
            return token
        else:
            print("❌ Server responded with 200 OK, but no token was found in the JSON.")
            return None

    except Exception as e:
        print(f"❌ Connection or Execution Error: {e}")
        return None
    
if __name__=="__main__":
    get_aws_token()
