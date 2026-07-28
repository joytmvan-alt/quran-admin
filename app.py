from flask import Flask, render_template_string, request, jsonify
import json, os

app = Flask(__name__)
CONFIG_FILE = "config.json"

# Inisialisasi konfigurasi bawaan
if not os.path.exists(CONFIG_FILE):
    with open(CONFIG_FILE, "w") as f:
        json.dump({
            "app_name": "Al-Qur'an Digital",
            "notification": "Selamat datang di aplikasi Al-Qur'an Digital!",
            "show_notification": True
        }, f)

def get_config():
    with open(CONFIG_FILE, "r") as f:
        return json.load(f)

def save_config(data):
    with open(CONFIG_FILE, "w") as f:
        json.dump(data, f)

HTML_PAGE = """
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Web Admin APK Quran</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: #121212; color: #fff; padding: 20px; }
        .card { background: #1e1e1e; max-width: 500px; margin: 0 auto; padding: 20px; border-radius: 12px; box-shadow: 0 4px 10px rgba(0,0,0,0.5); }
        h2 { color: #00bfa5; text-align: center; }
        label { display: block; margin-top: 15px; font-weight: bold; }
        input[type="text"], textarea { width: 100%; padding: 10px; margin-top: 5px; border-radius: 6px; border: 1px solid #333; background: #2a2a2a; color: #fff; box-sizing: border-box; }
        .checkbox-container { margin-top: 15px; display: flex; align-items: center; gap: 10px; }
        button { width: 100%; padding: 12px; background: #00bfa5; border: none; color: #fff; font-size: 16px; font-weight: bold; border-radius: 6px; margin-top: 20px; cursor: pointer; }
        button:hover { background: #00897b; }
        .alert { background: #2e7d32; color: white; padding: 10px; border-radius: 6px; margin-bottom: 15px; text-align: center; }
    </style>
</head>
<body>
    <div class="card">
        <h2>Panel Kontrol APK</h2>
        {% if msg %}<div class="alert">{{ msg }}</div>{% endif %}
        <form method="POST">
            <label>Nama Header APK (Di dalam App):</label>
            <input type="text" name="app_name" value="{{ config.app_name }}" required>

            <label>Notifikasi / Pengumuman APK:</label>
            <textarea name="notification" rows="3">{{ config.notification }}</textarea>

            <div class="checkbox-container">
                <input type="checkbox" name="show_notification" id="show_notif" {% if config.show_notification %}checked{% endif %}>
                <label for="show_notif" style="margin: 0;">Tampilkan Notifikasi di APK</label>
            </div>

            <button type="submit">Simpan & Sync ke APK</button>
        </form>
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    msg = ""
    config = get_config()
    if request.method == "POST":
        config["app_name"] = request.form.get("app_name")
        config["notification"] = request.form.get("notification")
        config["show_notification"] = 'show_notification' in request.form
        save_config(config)
        msg = "Pengaturan Berhasil Diperbarui!"
    return render_template_string(HTML_PAGE, config=config, msg=msg)

@app.route("/api/config", methods=["GET"])
def api_config():
    return jsonify(get_config())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
