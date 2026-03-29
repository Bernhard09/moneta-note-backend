from sqlalchemy import text
from app.db.database import engine

def test_connection():
    try:
        # Mencoba melakukan koneksi dan menjalankan query sederhana
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            print("--- Testing Database Connection ---")
            print(f"Result: {result.fetchone()}")
            print("✅ Koneksi ke PostgreSQL Berhasil!")
    except Exception as e:
        print(f"❌ Gagal konek ke Database: {e}")

if __name__ == "__main__":
    test_connection()