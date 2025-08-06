from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
import requests
from bs4 import BeautifulSoup

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def form():
    return """
    <html>
        <body>
            <h2>Scraper Facebook Ads Library</h2>
            <form action="/scrape" method="post">
                URL: <input type="text" name="url" style="width:400px"><br><br>
                <input type="submit" value="Scrapear">
            </form>
        </body>
    </html>
    """

@app.post("/scrape")
def scrape(url: str = Form(...)):
    try:
        r = requests.get(url)
        soup = BeautifulSoup(r.text, "html.parser")
        title = soup.title.string if soup.title else "Sin título"
        return {"url": url, "titulo_pagina": title}
    except Exception as e:
        return {"error": str(e)}
