---
layout: default
title: "Ressources"
permalink: /ressources/
---

{% include search.html index="/search-genially.json" card=".genially-card" placeholder="Rechercher un Genially..." %}

<section class="niveau-wrapper">
  {%- for niveau in site.niveaux %}
  <div class="niveau-block">
    <div class="niveau-header" data-toggle="niveau">
      <h2>{{ niveau }}</h2>
    </div>
    <div class="niveau-content">
      <div class="genially-grid">
        {%- assign items = site.genially | where: "niveau", niveau %}
        {%- for item in items %}
          {% include genially-card.html item=item %}
        {%- endfor %}
      </div>
    </div>
  </div>
  {%- endfor %}
</section>
