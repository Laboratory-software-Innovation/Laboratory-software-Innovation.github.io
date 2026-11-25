---
layout: page
title: Contact
permalink: /contact/
---

<style>
  .contact-page {
    font-family: 'Open Sans', sans-serif;
    max-width: 1050px;
    margin: 0 auto;
    padding: 20px 15px 60px;
  }

  .contact-page h1 {
    font-size: 38px;
    font-weight: 600;
    margin: 0 0 8px;
    padding-bottom: 14px;
    border-bottom: 1px solid #e2e8ec;
  }

  .contact-grid {
    display: grid;
    grid-template-columns: minmax(0, 3fr) minmax(0, 2fr);
    gap: 32px;
    margin-top: 28px;
    align-items: start;
  }

  .contact-map {
    position: relative;
    width: 100%;
    aspect-ratio: 4 / 3;
    border: 1px solid #e2e8ec;
    border-radius: 10px;
    overflow: hidden;
    background: #eef2f5;
  }

  .contact-map iframe {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    border: 0;
  }

  .contact-map-link {
    display: inline-block;
    margin-top: 10px;
    font-size: 14px;
  }

  .contact-details h2 {
    font-size: 22px;
    font-weight: 600;
    margin: 0 0 14px;
  }

  .contact-address {
    font-style: normal;
    line-height: 1.6;
    color: #444;
    margin-bottom: 20px;
  }

  .contact-address strong {
    color: #222;
  }

  .contact-list {
    list-style: none;
    padding: 0;
    margin: 0 0 22px;
  }

  .contact-list li {
    display: flex;
    gap: 10px;
    align-items: baseline;
    margin-bottom: 9px;
    line-height: 1.5;
  }

  .contact-list i {
    width: 18px;
    flex: 0 0 18px;
    text-align: center;
    color: #5d8aa8;
  }

  .contact-label {
    color: #888;
    font-size: 13px;
    min-width: 46px;
  }

  .contact-links {
    border-top: 1px solid #eee;
    padding-top: 16px;
  }

  .contact-join {
    margin-top: 22px;
    padding: 14px 16px;
    background: #f0f8ff;
    border: 1px solid #c9dfea;
    border-radius: 8px;
    font-size: 14px;
    line-height: 1.55;
    color: #444;
  }

  @media (max-width: 768px) {
    .contact-grid {
      grid-template-columns: 1fr;
      gap: 26px;
    }

    .contact-page h1 {
      font-size: 32px;
    }
  }
</style>

<div class="contact-page">

<h1>Contact</h1>

<div class="contact-grid">

  <div>
    <div class="contact-map">
      <iframe
        src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d2933.4975975868706!2d-83.21715628422824!3d42.67200082333651!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x8824ea8590e2c979%3A0x73bebad3e2aef6ab!2sEngineering+Center+-+Oakland+University!5e0!3m2!1sen!2sus!4v1471378886451"
        title="Map of the Engineering Center at Oakland University"
        referrerpolicy="no-referrer-when-downgrade"
        allowfullscreen></iframe>
    </div>
    <a class="contact-map-link" href="https://www.google.com/maps/search/?api=1&query=Engineering+Center+Oakland+University+115+Library+Drive+Rochester+MI" target="_blank" rel="noopener">
      <i class="fas fa-location-dot" aria-hidden="true"></i> Open in Google Maps
    </a>
  </div>

  <div class="contact-details">
    <h2>Contact Details</h2>

    <address class="contact-address">
      <strong>Dr. Mohammad Wardat</strong><br>
      Assistant Professor<br>
      Laboratory for Software Innovation<br>
      Department of Computer Science and Engineering<br>
      Oakland University<br>
      Engineering Center, Room 557<br>
      115 Library Drive<br>
      Rochester, MI 48309-4478<br>
      USA
    </address>

    <ul class="contact-list">
      <li>
        <i class="fas fa-phone" aria-hidden="true"></i>
        <span class="contact-label">Phone</span>
        <a href="tel:+12483702683">(248) 370-2683</a>
      </li>
      <li>
        <i class="fas fa-envelope" aria-hidden="true"></i>
        <span class="contact-label">Email</span>
        <a href="mailto:wardat@oakland.edu">wardat@oakland.edu</a>
      </li>
    </ul>

    <ul class="contact-list contact-links">
      <li>
        <i class="fas fa-building-columns" aria-hidden="true"></i>
        <a href="https://www.oakland.edu/secs/directory/wardat/" target="_blank" rel="noopener">Oakland University profile</a>
      </li>
      <li>
        <i class="fas fa-globe" aria-hidden="true"></i>
        <a href="https://wardat.github.io/" target="_blank" rel="noopener">Personal website</a>
      </li>
      <li>
        <i class="fas fa-graduation-cap" aria-hidden="true"></i>
        <a href="https://scholar.google.com/citations?user=04sYwigAAAAJ" target="_blank" rel="noopener">Google Scholar</a>
      </li>
      <li>
        <i class="fab fa-github" aria-hidden="true"></i>
        <a href="https://github.com/Laboratory-software-Innovation" target="_blank" rel="noopener">Lab GitHub</a>
      </li>
    </ul>

    <div class="contact-join">
      <strong>Prospective students:</strong> see
      <a href="{{ '/join/' | relative_url }}">Join the Lab</a> for open positions and how to apply.
    </div>
  </div>

</div>

</div>
