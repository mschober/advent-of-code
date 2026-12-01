import os, requests


from dotenv import load_dotenv
load_dotenv()

def get_input(INPUT_FILE, URL):
    if INPUT_FILE.exists():
        return INPUT_FILE.read_text()

    resp = requests.get(URL, cookies={"session": os.environ["AOC_SESSION"]})
    resp.raise_for_status()
    INPUT_FILE.write_text(resp.text)
    return resp.text
