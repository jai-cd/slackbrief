import os
import requests
from slack_bolt import App

app = App(token=os.environ["SLACK_BOT_TOKEN"], signing_secret=os.environ["SLACK_SIGNING_SECRET"])

@app.message()
def handle(message, say):
    name = message["text"].strip()
    r = requests.post("https://api.crustdata.com/company/enrich",
        json={"names": [name]},
        headers={"Authorization": f"Token {os.environ['CRUSTDATA_API_KEY']}"})
    data = r.json()
    if data:
        c = data[0]
        say(f"{c.get('name')} — {c.get('headcount')} employees, {c.get('industry')}")
    else:
        say(f"No match for {name}")

if __name__ == "__main__":
    app.start(3000)
