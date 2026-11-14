r"""
Sabro Networks — Local Google Drive Synchronization Engine.
Automatically detects Google Drive desktop mounts (e.g. G:\My Drive, %USERPROFILE%\Google Drive)
or uses a user-defined Google Drive folder to continuously sync and back up the Sabro Networks database.
"""
import os
import sys
import shutil
import sqlite3
from datetime import datetime, timezone

def find_default_google_drive_path():
    """
    Scans common Windows Google Drive desktop mount locations:
    1. G:\\My Drive (Default Google Drive for Desktop virtual drive)
    2. G:\\
    3. Drive letters D: through Z: with 'My Drive'
    4. %USERPROFILE%\\Google Drive
    5. %USERPROFILE%\\GoogleDrive
    """
    user_home = os.path.expanduser("~")
    candidates = [
        r"G:\My Drive",
        r"G:\Shared drives",
        r"G:",
        os.path.join(user_home, "Google Drive"),
        os.path.join(user_home, "GoogleDrive"),
        os.path.join(user_home, "My Drive"),
    ]
    
    # Check drive letters D through Z for 'My Drive'
    for letter in "GDEFHIJKLMNOPQRSTUVWXYZ":
        drive_path = f"{letter}:\\My Drive"
        if os.path.exists(drive_path) and drive_path not in candidates:
            candidates.insert(0, drive_path)

    for p in candidates:
        if os.path.exists(p) and os.path.isdir(p):
            return p
    return None


def get_configured_gdrive_path(conn=None):
    """
    Returns user-configured or auto-detected Google Drive folder.
    First checks environment variable GOOGLE_DRIVE_PATH, then system settings, then auto-detection.
    """
    # 1. Environment Variable
    env_path = os.environ.get("GOOGLE_DRIVE_PATH", "").strip()
    if env_path and os.path.exists(env_path):
        return env_path

    # 2. Database System Settings
    close_after = False
    if conn is None:
        try:
            import db
            conn = db.get_db()
            close_after = True
        except Exception:
            conn = None

    if conn is not None:
        try:
            row = conn.execute("SELECT value FROM settings WHERE key = 'gdrive_sync_path'").fetchone()
            if row and row[0] and os.path.exists(row[0].strip()):
                if close_after:
                    conn.close()
                return row[0].strip()
        except Exception:
            pass
        if close_after:
            try:
                conn.close()
            except Exception:
                pass

    # 3. Auto-detected default path
    return find_default_google_drive_path()


def is_gdrive_available(custom_path=None):
    """Returns True if a Google Drive sync path is currently reachable and writable."""
    path = custom_path or get_configured_gdrive_path()
    if not path or not os.path.exists(path):
        return False
    try:
        test_file = os.path.join(path, ".sabro_write_test.tmp")
        with open(test_file, "w") as f:
            f.write("ok")
        os.remove(test_file)
        return True
    except Exception:
        return False


def sync_database_to_gdrive(custom_target_path=None):
    """
    Atomically creates a clean database backup snapshot directly inside the user's Google Drive.
    Stores:
      1. Live replica: <gdrive>/Sabro Networks/sabro_isp.db (latest state)
      2. Timestamped archive: <gdrive>/Sabro Networks/Backups/sabro_backup_<timestamp>.db
    """
    import db

    target_gdrive = custom_target_path or get_configured_gdrive_path()
    if not target_gdrive:
        return {
            "success": False,
            "message": "Google Drive path not found. Please install Google Drive for Desktop or specify a custom folder in Settings.",
            "synced_file": None
        }

    sabro_folder = os.path.join(target_gdrive, "Sabro Networks")
    backups_folder = os.path.join(sabro_folder, "Backups")
    os.makedirs(backups_folder, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    archive_filename = f"sabro_backup_{timestamp}.db"
    archive_path = os.path.join(backups_folder, archive_filename)
    live_replica_path = os.path.join(sabro_folder, "sabro_isp.db")

    # Use atomic SQLite online backup API to ensure 0-corruption snapshot
    source_conn = db.get_db()
    
    # 1. Archive snapshot
    dest_conn_archive = sqlite3.connect(archive_path)
    with dest_conn_archive:
        source_conn.backup(dest_conn_archive)
    dest_conn_archive.close()

    # 2. Live replica
    dest_conn_live = sqlite3.connect(live_replica_path)
    with dest_conn_live:
        source_conn.backup(dest_conn_live)
    dest_conn_live.close()

    source_conn.close()

    # Prune archives older than 30 versions to avoid clutter
    try:
        archives = [os.path.join(backups_folder, f) for f in os.listdir(backups_folder) if f.startswith("sabro_backup_") and f.endswith(".db")]
        archives.sort(key=os.path.getmtime, reverse=True)
        for old in archives[30:]:
            try:
                os.remove(old)
            except Exception:
                pass
    except Exception:
        pass

    file_size = os.path.getsize(archive_path)

    # Record sync timestamp in database settings
    try:
        conn = db.get_db()
        now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        conn.execute("INSERT OR REPLACE INTO settings (key, value) VALUES ('gdrive_last_synced', ?)", (now_str,))
        conn.commit()
        conn.close()
    except Exception:
        pass

    return {
        "success": True,
        "message": f"Successfully synced database to Google Drive ({file_size:,} bytes).",
        "archive_path": archive_path,
        "live_path": live_replica_path,
        "folder": sabro_folder,
        "timestamp": timestamp,
        "file_size": file_size
    }
