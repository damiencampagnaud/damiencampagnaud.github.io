---
layout: default
title: "Contact - Damien CAMPAGNAUD"
permalink: /contact/
emails:
  - monsieurcampagnaud@gmail.com
  - damien.campagnaud@ac-bordeaux.fr
---

<div class="contact-container">

  <img src="{{ '/assets/images/Logo.png' | relative_url }}" alt="Logo Damien Campagnaud" class="contact-logo">

  <div class="contact-text">
    Vous pouvez me contacter aux adresses suivantes :
  </div>

  {%- for email in page.emails %}
  <button type="button" class="email-link" data-copy="{{ email }}" title="Copier l'adresse">{{ email }}</button>
  {%- endfor %}

  <div class="copy-message" role="status" aria-live="polite">Adresse copiée dans le presse-papier ✓</div>

</div>
