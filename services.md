---
layout: default
title: Services
---

<style>
.services-page {
  max-width: 95%;
  margin: 45px auto;
}

.services-header {
  background: #f0f8ff;
  border: 1px solid #c9dfea;
  border-radius: 10px 10px 0 0;
  padding: 22px 25px;
  text-align: left;
}

.services-header h1 {
  margin: 0 0 6px;
  font-size: 28px;
  font-weight: 600;
}

.services-header p {
  margin: 0;
  color: #666;
  font-size: 15px;
}

.services-grid {
  background: #fff;
  border-left: 1px solid #c9dfea;
  border-right: 1px solid #c9dfea;
  padding: 25px;
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 20px;
}

.service-card {
  border: 1px solid #e1e8ec;
  border-radius: 8px;
  padding: 22px;
  text-align: left;
  background: #fff;
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.service-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 14px rgba(0, 0, 0, 0.08);
}

.service-card h2 {
  margin: 0 0 10px;
  font-size: 19px;
  font-weight: 600;
}

.service-card p {
  margin: 0;
  font-size: 15px;
  line-height: 1.6;
  color: #555;
}

.services-footer {
  background: #f0f8ff;
  border: 1px solid #c9dfea;
  border-top: none;
  border-radius: 0 0 10px 10px;
  padding: 16px;
  text-align: center;
  color: #666;
  font-size: 14px;
}

@media (max-width: 700px) {
  .services-grid {
    grid-template-columns: 1fr;
  }
}
</style>

<div class="services-page">

  <div class="services-header">
    <h1>Services</h1>
    <p>
      Research, academic, and professional services provided by the
      Laboratory for Software Innovation.
    </p>
  </div>

  <div class="services-grid">

    {% for service in site.data.services %}
    <article class="service-card">

      <h2>{{ service.title }}</h2>

      <p>
        {{ service.description }}
      </p>

    </article>
    {% endfor %}

  </div>

  <div class="services-footer">
    Laboratory for Software Innovation · Oakland University
  </div>

</div>