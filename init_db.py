from app import db, User, app

# Gunakan application context
with app.app_context():
    # Hapus semua tabel (opsional kalau mau mulai dari nol)
    db.drop_all()
    db.create_all()

    # Buat user admin default
    admin = User(username="admin", password="admin123")
    db.session.add(admin)
    db.session.commit()

    print("Database berhasil diinisialisasi. Akun admin dibuat.")
