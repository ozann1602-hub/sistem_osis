{% extends 'base.html' %}
{% block content %}
<h2>Dashboard Admin</h2>
<p>Selamat datang, {{ current_user.username }}!</p>
<a href="{{ url_for('anggota') }}">Kelola Anggota</a> |
<a href="{{ url_for('kegiatan') }}">Kelola Kegiatan</a>
{% endblock %}

