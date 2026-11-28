import requests


def black_box_recon(url: str):
    try:
        response = requests.head(url)
        if response.status_code == 200:
            print("Black Box Findings:")
            print(f"Server: {response.headers.get('Server', 'Unknown')}")
            print(f"Content-Type: {response.headers.get('Content-Type', 
'Unknown')}")
        else:
            print(f"Error: {response.status_code}")
    except Exception as e:
        print(f"Error: {e}")


url = "http://python.com"
known_info = {"server": "Apache 2.4", "vulns": "Check CVE-2021-1234"}
black_box_recon(url)
