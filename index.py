{% extends 'base.html' %}
{% block content %}
<h2>Daftar Kegiatan OSIS</h2>
<ul>
{% for keg in kegiatan %}
    <li>{{ keg.nama_kegiatan }} - {{ keg.tanggal }}</li>
{% endfor %}
</ul>
{% endblock %}

