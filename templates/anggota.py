{% extends 'base.html' %}
{% block content %}
<h2>Data Anggota OSIS</h2>
<ul>
{% for a in anggota_list %}
    <li>{{ a.nama }} - {{ a.jabatan }}</li>
{% endfor %}
</ul>
{% endblock %}

