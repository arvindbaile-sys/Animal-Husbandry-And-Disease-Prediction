import sqlite3

conn = sqlite3.connect('pashu.db')
cursor = conn.cursor()

# Check if milk_record table exists
cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='milk_record'")
if cursor.fetchone():
    cursor.execute("PRAGMA table_info(milk_record)")
    columns = [col[1] for col in cursor.fetchall()]
    if 'animal' not in columns:
        cursor.execute("ALTER TABLE milk_record ADD COLUMN animal TEXT DEFAULT 'cow'")
        print("✅ milk_record मध्ये 'animal' स्तंभ जोडला")
else:
    print("⚠️ milk_record table does not exist yet. Run Flask app first to create tables.")

# Similarly for feed_record
cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='feed_record'")
if cursor.fetchone():
    cursor.execute("PRAGMA table_info(feed_record)")
    columns = [col[1] for col in cursor.fetchall()]
    if 'animal' not in columns:
        cursor.execute("ALTER TABLE feed_record ADD COLUMN animal TEXT DEFAULT 'cow'")
        print("✅ feed_record मध्ये 'animal' स्तंभ जोडला")
else:
    print("⚠️ feed_record table does not exist yet.")

conn.commit()
conn.close()
print("मायग्रेशन पूर्ण.")