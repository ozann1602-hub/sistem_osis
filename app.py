from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user

app = Flask(__name__)
app.config['SECRET_KEY'] = 'rahasia123'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"

# ------------------ Models ------------------
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True)
    password = db.Column(db.String(150))

class Member(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(150))
    kelas = db.Column(db.String(50))
    jabatan = db.Column(db.String(100))

class Activity(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nama_kegiatan = db.Column(db.String(150))
    tanggal = db.Column(db.String(50))
    deskripsi = db.Column(db.String(500))

class Announcement(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    judul = db.Column(db.String(150))
    isi = db.Column(db.String(500))
    tanggal = db.Column(db.String(50))

# ------------------ Login Manager ------------------
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# ------------------ Routes ------------------
@app.route('/')
def home():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username=username, password=password).first()
        if user:
            login_user(user)
            return redirect(url_for('dashboard'))
        return "Login gagal!"
    return render_template('login.html')

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html', user=current_user)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

# ------------------ CRUD Members ------------------
@app.route('/members')
@login_required
def members():
    all_members = Member.query.all()
    return render_template('members.html', members=all_members)

@app.route('/add_member', methods=['GET','POST'])
@login_required
def add_member():
    if request.method == 'POST':
        nama = request.form['nama']
        kelas = request.form['kelas']
        jabatan = request.form['jabatan']
        new_member = Member(nama=nama, kelas=kelas, jabatan=jabatan)
        db.session.add(new_member)
        db.session.commit()
        return redirect(url_for('members'))
    return render_template('add_member.html')

@app.route('/edit_member/<int:id>', methods=['GET','POST'])
@login_required
def edit_member(id):
    member = Member.query.get(id)
    if request.method == 'POST':
        member.nama = request.form['nama']
        member.kelas = request.form['kelas']
        member.jabatan = request.form['jabatan']
        db.session.commit()
        return redirect(url_for('members'))
    return render_template('edit_member.html', member=member)

@app.route('/delete_member/<int:id>')
@login_required
def delete_member(id):
    member = Member.query.get(id)
    db.session.delete(member)
    db.session.commit()
    return redirect(url_for('members'))

# ------------------ CRUD Activities ------------------
@app.route('/activities')
@login_required
def activities():
    all_activities = Activity.query.all()
    return render_template('activities.html', activities=all_activities)

@app.route('/add_activity', methods=['GET','POST'])
@login_required
def add_activity():
    if request.method == 'POST':
        nama_kegiatan = request.form['nama_kegiatan']
        tanggal = request.form['tanggal']
        deskripsi = request.form['deskripsi']
        new_activity = Activity(nama_kegiatan=nama_kegiatan, tanggal=tanggal, deskripsi=deskripsi)
        db.session.add(new_activity)
        db.session.commit()
        return redirect(url_for('activities'))
    return render_template('add_activity.html')

@app.route('/edit_activity/<int:id>', methods=['GET','POST'])
@login_required
def edit_activity(id):
    activity = Activity.query.get(id)
    if request.method == 'POST':
        activity.nama_kegiatan = request.form['nama_kegiatan']
        activity.tanggal = request.form['tanggal']
        activity.deskripsi = request.form['deskripsi']
        db.session.commit()
        return redirect(url_for('activities'))
    return render_template('edit_activity.html', activity=activity)

@app.route('/delete_activity/<int:id>')
@login_required
def delete_activity(id):
    activity = Activity.query.get(id)
    db.session.delete(activity)
    db.session.commit()
    return redirect(url_for('activities'))

# ------------------ CRUD Announcements ------------------
@app.route('/announcements')
@login_required
def announcements():
    all_announcements = Announcement.query.all()
    return render_template('announcements.html', announcements=all_announcements)

@app.route('/add_announcement', methods=['GET','POST'])
@login_required
def add_announcement():
    if request.method == 'POST':
        judul = request.form['judul']
        isi = request.form['isi']
        tanggal = request.form['tanggal']
        new_announcement = Announcement(judul=judul, isi=isi, tanggal=tanggal)
        db.session.add(new_announcement)
        db.session.commit()
        return redirect(url_for('announcements'))
    return render_template('add_announcement.html')

@app.route('/edit_announcement/<int:id>', methods=['GET','POST'])
@login_required
def edit_announcement(id):
    announcement = Announcement.query.get(id)
    if request.method == 'POST':
        announcement.judul = request.form['judul']
        announcement.isi = request.form['isi']
        announcement.tanggal = request.form['tanggal']
        db.session.commit()
        return redirect(url_for('announcements'))
    return render_template('edit_announcement.html', announcement=announcement)

@app.route('/delete_announcement/<int:id>')
@login_required
def delete_announcement(id):
    announcement = Announcement.query.get(id)
    db.session.delete(announcement)
    db.session.commit()
    return redirect(url_for('announcements'))

# ------------------ Run App ------------------
if __name__ == '__main__':
    with app.app_context():  # <-- ini yang dibutuhkan
        db.create_all()
        # buat default admin jika belum ada
        if not User.query.filter_by(username="admin").first():
            admin = User(username="admin", password="admin123")
            db.session.add(admin)
            db.session.commit()
    app.run(debug=True)

