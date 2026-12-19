import os
import shutil
import uuid
import psycopg2
from mutagen.mp3 import MP3

# ------------------- CONFIG -------------------
MUSIC_FOLDER = r"C:\Users\arul\Music\new"   # <-- CHANGE to your MP3 folder
UPLOAD_DIR   = r"D:\SOFTWERE_PROJECTS\Web_Development\MusicFlow\backend\uploads"

DB = dict(
    host="localhost",
    port=5432,
    dbname="musicflow",
    user="postgres",
    password="2424"   # <-- CHANGE to your real password
)
# ----------------------------------------------

os.makedirs(UPLOAD_DIR, exist_ok=True)

conn = psycopg2.connect(**DB)
cur = conn.cursor()

files = [f for f in os.listdir(MUSIC_FOLDER) if f.lower().endswith(".mp3")]
print(f"Found {len(files)} MP3 files in {MUSIC_FOLDER}\n")

inserted = 0
skipped = 0

for fname in files:
    src = os.path.join(MUSIC_FOLDER, fname)

    # ---- Read tags ----
    try:
        audio = MP3(src)
        title = (
            audio.tags.get("TIT2").text[0]
            if audio.tags and "TIT2" in audio.tags
            else os.path.splitext(fname)[0]
        )
        artist = (
            audio.tags.get("TPE1").text[0]
            if audio.tags and "TPE1" in audio.tags
            else "Unknown Artist"
        )
        album = (
            audio.tags.get("TALB").text[0]
            if audio.tags and "TALB" in audio.tags
            else "Bulk Import"
        )
        duration = int(audio.info.length) if audio.info else 0
    except Exception as e:
        print(f"⚠️  Skipped {fname}: {e}")
        skipped += 1
        continue

    # ---- Copy file to uploads/ with UUID prefix ----
    safe = fname.replace(" ", "_")
    new_name = f"{uuid.uuid4()}_{safe}"
    dest = os.path.join(UPLOAD_DIR, new_name)

    try:
        shutil.copy2(src, dest)
    except Exception as e:
        print(f"⚠️  Could not copy {fname}: {e}")
        skipped += 1
        continue

    audio_url = f"/uploads/{new_name}"

    # ---- Insert into PostgreSQL ----
    try:
        cur.execute(
            "INSERT INTO song (title, artist, album, audio_url, duration_seconds) "
            "VALUES (%s, %s, %s, %s, %s)",
            (title, artist, album, audio_url, duration)
        )
        inserted += 1
        print(f"✅ Inserted: {title} — {artist}  ({duration}s)")
    except Exception as e:
        print(f"❌ DB insert failed for {fname}: {e}")
        conn.rollback()
        os.remove(dest)  # undo file copy
        skipped += 1

conn.commit()
cur.close()
conn.close()

print(f"\nDone. Inserted: {inserted}   Skipped: {skipped}")