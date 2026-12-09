---
layout: default
title: "Damien CAMPAGNAUD - Créations Genially et ressources en SVT"
---

<div class="home-wrapper">

  <section class="genially-section">
    <h2>Publication à la une</h2>
  </section>

  <div class="home-publication-grid">
    {%- assign latest_publication = site.publications | sort: "date" | last %}
    {%- if latest_publication %}
      {% include publication-card.html item=latest_publication class="home-publication-card collapsed" %}
    {%- endif %}
  </div>

  <section class="genially-section">
    <h2>Accès rapide aux Genially</h2>
  </section>

  <div class="home-genially-grid">
    {%- for item in site.genially %}
    <a class="home-card" href="{{ item.genially_url }}" target="_blank" rel="noopener">
      <img src="{{ item.image | relative_url }}" alt="{{ item.title }}">
      <div class="home-card-overlay">
        <h3>{{ item.title }}</h3>
        <p>{{ item.niveau }}</p>
      </div>
    </a>
    {%- endfor %}
  </div>

</div>
