import os
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import yt_dlp

app = Flask(__name__, static_folder='.')
CORS(app)

@app.route('/')
def home():
    return send_from_directory('.', 'index.html')

@app.route('/api/health')
def health():
    return jsonify({'status': 'ok'})

@app.route('/api/download', methods=['POST'])
def extract_download():
    data = request.get_json(silent=True) or {}
    url = (data.get('url') or '').strip()
    fmt = data.get('format', 'mp4')
    if not url:
        return jsonify({'error': 'يرجى إدخال رابط صحيح'}), 400

    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
        'js_runtimes': {'node': {}},
        'format': 'bestaudio/best' if fmt == 'mp3' else 'best[ext=mp4]/best',
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            if fmt == 'image':
                dl_url = info.get('thumbnail') or info.get('url')
            else:
                formats = info.get('formats') or []
                dl_url = info.get('url')
                if not dl_url and formats:
                    dl_url = formats[-1].get('url')
            return jsonify({'title': info.get('title'), 'download_url': dl_url})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
