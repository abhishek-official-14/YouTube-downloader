
# from flask import Flask, render_template, request, jsonify, send_file
# import yt_dlp
# import os
# import uuid
# import shutil

# app = Flask(__name__)
# DOWNLOAD_DIR = "downloads"
# os.makedirs(DOWNLOAD_DIR, exist_ok=True)

# # Explicit ffmpeg directory (Windows)
# FFMPEG_DIR = r"C:\Users\ASUS\Downloads\ffmpeg\bin"

# def find_downloaded_file(base_name):
#     """
#     Find the file(s) in DOWNLOAD_DIR that start with base_name.
#     Prefer .mp4/.mp3 if present, otherwise return the largest candidate.
#     """
#     candidates = [os.path.join(DOWNLOAD_DIR, f) for f in os.listdir(DOWNLOAD_DIR) if f.startswith(base_name)]
#     if not candidates:
#         return None
#     # prefer final extensions
#     for ext in (".mp4", ".mp3"):
#         for c in candidates:
#             if c.lower().endswith(ext):
#                 return c
#     # fallback: largest file
#     return max(candidates, key=os.path.getsize)


# # -------- Video + Audio download (MP4) --------
# @app.route("/download_video", methods=["POST"])
# def download_video():
#     data = request.get_json(silent=True) or {}
#     url = data.get("url")
#     quality = data.get("quality", "1080")

#     if not url:
#         return jsonify({"error": "URL required"}), 400

#     base_name = str(uuid.uuid4())
#     out_template = os.path.join(DOWNLOAD_DIR, base_name + ".%(ext)s")

#     ydl_opts = {
#         "format": f"bestvideo[height<={quality}]+bestaudio/best[height<={quality}]",
#         "outtmpl": out_template,
#         "merge_output_format": "mp4",
#         "ffmpeg_location": FFMPEG_DIR,  # 🔥 use folder (ffmpeg + ffprobe)
#     }

#     try:
#         with yt_dlp.YoutubeDL(ydl_opts) as ydl:
#             ydl.download([url])

#         final_file = find_downloaded_file(base_name)
#         if not final_file or not os.path.exists(final_file):
#             return jsonify({"error": "Download finished but output file not found."}), 500

#         return send_file(final_file, as_attachment=True)
#     except Exception as e:
#         return jsonify({"error": str(e)}), 500


# # -------- Only Audio download (MP3) --------
# @app.route("/download_audio", methods=["POST"])
# def download_audio():
#     data = request.get_json(silent=True) or {}
#     url = data.get("url")

#     if not url:
#         return jsonify({"error": "URL required"}), 400

#     base_name = str(uuid.uuid4())
#     out_template = os.path.join(DOWNLOAD_DIR, base_name + ".%(ext)s")

#     ydl_opts = {
#         "format": "bestaudio/best",
#         "outtmpl": out_template,
#         "postprocessors": [{
#             "key": "FFmpegExtractAudio",
#             "preferredcodec": "mp3",
#             "preferredquality": "192",
#         }],
#         "ffmpeg_location": FFMPEG_DIR,  # 🔥 use folder
#     }

#     try:
#         with yt_dlp.YoutubeDL(ydl_opts) as ydl:
#             ydl.download([url])

#         final_file = find_downloaded_file(base_name)
#         if not final_file or not os.path.exists(final_file):
#             return jsonify({"error": "Download finished but output file not found."}), 500

#         return send_file(final_file, as_attachment=True)
#     except Exception as e:
#         return jsonify({"error": str(e)}), 500


# @app.route("/")
# def home():
#     return render_template("index.html")


# if __name__ == "__main__":
#     app.run(debug=True, port=5000)










# from flask import Flask, render_template, request, jsonify, send_file
# import yt_dlp
# import os
# import uuid
# from io import BytesIO
# import tempfile

# app = Flask(__name__)

# # Explicit ffmpeg + ffprobe paths (Windows)
# FFMPEG_EXE = r"C:\Users\ASUS\Downloads\ffmpeg\bin\ffmpeg.exe"
# FFPROBE_EXE = r"C:\Users\ASUS\Downloads\ffmpeg\bin\ffprobe.exe"

# # -------- Video + Audio download (MP4) --------
# @app.route("/download_video", methods=["POST"])
# def download_video():
#     data = request.get_json(silent=True) or {}
#     url = data.get("url")
#     quality = data.get("quality", "1080")

#     if not url:
#         return jsonify({"error": "URL required"}), 400

#     # Temporary file
#     with tempfile.NamedTemporaryFile(suffix=".mp4", delete=False) as tmpfile:
#         out_template = tmpfile.name

#     ydl_opts = {
#         "format": f"bestvideo[height<={quality}]+bestaudio/best[height<={quality}]",
#         "outtmpl": out_template,
#         "merge_output_format": "mp4",
#         "ffmpeg_location": FFMPEG_EXE,
#         "ffprobe_location": FFPROBE_EXE,
#     }

#     try:
#         with yt_dlp.YoutubeDL(ydl_opts) as ydl:
#             ydl.download([url])

#         # Load into memory
#         buffer = BytesIO()
#         with open(out_template, "rb") as f:
#             buffer.write(f.read())
#         buffer.seek(0)

#         # Delete temp file
#         os.remove(out_template)

#         return send_file(
#             buffer,
#             as_attachment=True,
#             download_name=f"{uuid.uuid4()}.mp4",
#             mimetype="video/mp4"
#         )
#     except Exception as e:
#         return jsonify({"error": str(e)}), 500


# # -------- Only Audio download (MP3) --------
# @app.route("/download_audio", methods=["POST"])
# def download_audio():
#     data = request.get_json(silent=True) or {}
#     url = data.get("url")

#     if not url:
#         return jsonify({"error": "URL required"}), 400

#     with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tmpfile:
#         out_template = tmpfile.name

#     ydl_opts = {
#         "format": "bestaudio/best",
#         "outtmpl": out_template,
#         "postprocessors": [{
#             "key": "FFmpegExtractAudio",
#             "preferredcodec": "mp3",
#             "preferredquality": "192",
#         }],
#         "ffmpeg_location": FFMPEG_EXE,
#         "ffprobe_location": FFPROBE_EXE,
#     }

#     try:
#         with yt_dlp.YoutubeDL(ydl_opts) as ydl:
#             ydl.download([url])

#         # Load into memory
#         buffer = BytesIO()
#         with open(out_template, "rb") as f:
#             buffer.write(f.read())
#         buffer.seek(0)

#         # Delete temp file
#         os.remove(out_template)

#         return send_file(
#             buffer,
#             as_attachment=True,
#             download_name=f"{uuid.uuid4()}.mp3",
#             mimetype="audio/mpeg"
#         )
#     except Exception as e:
#         return jsonify({"error": str(e)}), 500


# @app.route("/")
# def home():
#     return render_template("index.html")


# if __name__ == "__main__":
#     app.run(debug=True, port=5000)





from flask import Flask, render_template, request, jsonify, send_file
import yt_dlp
from io import BytesIO
import uuid
import tempfile
import os

app = Flask(__name__)

# -------- Video + Audio download (MP4) --------
@app.route("/download_video", methods=["POST"])
def download_video():
    data = request.get_json(silent=True) or {}
    url = data.get("url")
    quality = data.get("quality", "1080")

    if not url:
        return jsonify({"error": "URL required"}), 400

    # Temporary file
    with tempfile.NamedTemporaryFile(suffix=".mp4", delete=False) as tmpfile:
        out_template = tmpfile.name

    ydl_opts = {
        "format": f"bestvideo[height<={quality}]+bestaudio/best[height<={quality}]",
        "outtmpl": out_template,
        "merge_output_format": "mp4",
        # ffmpeg_location NOT needed, uses system PATH
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        # Load into memory
        buffer = BytesIO()
        with open(out_template, "rb") as f:
            buffer.write(f.read())
        buffer.seek(0)

        # Delete temp file
        os.remove(out_template)

        return send_file(
            buffer,
            as_attachment=True,
            download_name=f"{uuid.uuid4()}.mp4",
            mimetype="video/mp4"
        )
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# -------- Only Audio download (MP3) --------
@app.route("/download_audio", methods=["POST"])
def download_audio():
    FFMPEG_EXE = r"C:\Users\ASUS\Downloads\ffmpeg\bin\ffmpeg.exe"
    FFPROBE_EXE = r"C:\Users\ASUS\Downloads\ffmpeg\bin\ffprobe.exe"


    data = request.get_json(silent=True) or {}
    url = data.get("url")

    if not url:
        return jsonify({"error": "URL required"}), 400

    # Temporary file
    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tmpfile:
        out_template = tmpfile.name

    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": out_template,
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }],
        # ffmpeg_location NOT needed, uses system PATH
        "ffmpeg_location": FFMPEG_EXE,
        "ffprobe_location": FFPROBE_EXE,

    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        # Load into memory
        buffer = BytesIO()
        with open(out_template, "rb") as f:
            buffer.write(f.read())
        buffer.seek(0)

        # Delete temp file
        os.remove(out_template)

        return send_file(
            buffer,
            as_attachment=True,
            download_name=f"{uuid.uuid4()}.mp3",
            mimetype="audio/mpeg"
        )
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# -------- Home Route --------
@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True, port=5000)




