{% extends 'base.html' %}
{% block content %}
<h2>Data Kegiatan OSIS</h2>
<ul>
{% for k in kegiatan_list %}
    <li>{{ k.nama_kegiatan }} - {{ k.tanggal }}</li>
{% endfor %}
</ul>
{% endblock %}

