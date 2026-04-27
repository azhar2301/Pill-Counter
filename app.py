from flask import Flask, render_template, jsonify, request
import subprocess
import os
import threading
import webbrowser

app = Flask(__name__)

process = None
camera_running = False


# auto ngebuka browser
def open_browser():
    webbrowser.open("http://127.0.0.1:5000")


# home
@app.route("/")
def home():
    return render_template("index.html")


# toogle camera & milih warna
@app.route("/toggle", methods=["POST"])
def toggle():
    global process, camera_running

    selected_color = request.json.get("color", "green")

    if not camera_running:
        # start camera
        if os.path.exists("stop.txt"):
            os.remove("stop.txt")

        process = subprocess.Popen(
            ["python", "detection.py", selected_color]
        )

        camera_running = True

        return jsonify({"status": "started"})

    else:
        # stop camera
        with open("stop.txt", "w") as f:
            f.write("stop")

        camera_running = False

        return jsonify({"status": "stopped"})


# nutup program & nutup tab browser
@app.route("/quit")
def quit_program():
    global process

    # stop detection dulu
    if process:
        try:
            with open("stop.txt", "w") as f:
                f.write("stop")

            process.terminate()
            process = None
        except:
            pass

    # delay supaya response sempat terkirim ke browser
    def shutdown():
        os._exit(0)

    threading.Timer(0.5, shutdown).start()

    return jsonify({"status": "closed"})


# nge run app

if __name__ == "__main__":
    threading.Timer(1, open_browser).start()
    app.run(debug=True, use_reloader=False)