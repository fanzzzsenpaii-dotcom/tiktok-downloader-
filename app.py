from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/download", methods=["POST"])
def download():
    data = request.get_json()
    tiktok_url = data.get("url")

    if not tiktok_url:
        return jsonify({"success": False, "message": "URL tidak boleh kosong"}), 400

    api_url = "https://www.tikwm.com/api/"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    payload = {"url": tiktok_url, "hd": 1}

    try:
        response = requests.post(api_url, data=payload, headers=headers, timeout=15)
        res_data = response.json()

        if res_data.get("code") == 0:
            video_info = {
                "title": res_data["data"].get("title", "TikTok Video"),
                "cover": res_data["data"].get("cover"),
                "no_watermark": res_data["data"].get("play"),
                "music": res_data["data"].get("music")
            }
            return jsonify({"success": True, "data": video_info})
        else:
            return jsonify({"success": False, "message": "Video tidak ditemukan atau privat."}), 400

    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
  
