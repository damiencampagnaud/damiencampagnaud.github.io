---
layout: default
title: "Publications"
permalink: /publications/
---

{% include search.html index="/search-publications.json" card=".publication-card" placeholder="Rechercher une publication..." hide="true" %}

{%- assign years = site.publications | sort: "date" | reverse | group_by: "year" | sort: "name" | reverse %}
{%- for year in years %}
<div class="year-block expanded">
  <div class="year-toggle" data-toggle="year">{{ year.name }}</div>
  <div class="year-content">
    {%- for item in year.items %}
      {% include publication-card.html item=item %}
    {%- endfor %}
  </div>
</div>
{%- endfor %}
