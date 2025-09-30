from flask import Flask, render_template
import requests

app = Flask(__name__)
# ntk
#  #clsReplace this with your actual API key
NEWS_API_KEY = '7233e5f917414089aa526ffbd1a1d116'

def get_news():
    url = f'https://newsapi.org/v2/top-headlines?country=us&apiKey={NEWS_API_KEY}'
    response = requests.get(url)
    data = response.json()
    return data['articles'] if data['status'] == 'ok' else []

@app.route('/')
def home():
    articles = get_news()
    return render_template('index.html', articles=articles)

if __name__ == '__main__':
    app.run(debug=True)
