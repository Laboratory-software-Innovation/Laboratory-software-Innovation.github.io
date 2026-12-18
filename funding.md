---

layout: page
title: Funding
permalink: /funding/
---

<style>
  .funding-page {
    margin: 0 auto;
    padding: 20px 15px 60px;
  }

  .funding-header {
    text-align: center;
    margin-bottom: 30px;
  }

  .funding-header h1 {
    font-size: 38px;
    font-weight: 600;
    margin-bottom: 12px;
  }

  .funding-header p {
    color: #666;
    font-size: 17px;
    line-height: 1.6;
    max-width: 750px;
    margin: 0 auto;
  }

  .funding-project {
    background: #fff;
    border: 1px solid #e2e8ec;
    border-radius: 10px;
    padding: 25px 28px;
    margin-bottom: 25px;
    box-shadow: 0 2px 6px rgba(0, 0, 0, 0.04);
    transition: all 0.2s ease;
  }

  .funding-project:hover {
    transform: translateY(-2px);
    box-shadow: 0 5px 15px rgba(0, 0, 0, 0.08);
    border-color: #c9dfea;
  }

  .funding-top {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 20px;
    margin-bottom: 15px;
  }

  .funding-agency {
    color: #5d8aa8;
    font-size: 13px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.8px;
  }

  .funding-ack {
    text-align: center;
    background: #fff;
    border: 1px solid #e2e8ec;
    border-radius: 10px;
    padding: 26px 28px 30px;
    margin-bottom: 45px;
    box-shadow: 0 2px 6px rgba(0, 0, 0, 0.04);
  }

  .funding-ack h2 {
    font-size: 22px;
    font-weight: 600;
    margin: 0 0 10px;
  }

  .funding-ack p {
    color: #444;
    font-size: 16px;
    line-height: 1.6;
    max-width: 680px;
    margin: 0 auto 22px;
  }

  .funding-ack-logos {
    display: flex;
    justify-content: center;
    align-items: center;
    flex-wrap: wrap;
    gap: 24px 36px;
  }

  .funding-ack-logo {
    display: block;
    margin: 0;
    border-radius: 0;
    width: auto;
    transition: opacity 0.2s ease;
  }

  .funding-ack-logos a:hover .funding-ack-logo {
    opacity: 0.8;
  }

  .funding-ack-logo--nsf {
    height: 90px;
  }

  .funding-ack-logo--nairr {
    height: 30px;
    max-width: 100%;
  }

  .funding-ack-logo--ou {
    height: 64px;
  }

  .funding-badges {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
    justify-content: flex-end;
  }

  .funding-role {
    white-space: nowrap;
    background: #5d8aa8;
    color: #fff;
    border-radius: 20px;
    padding: 4px 11px;
    font-size: 12px;
    font-weight: 600;
  }

  .funding-project--completed .funding-status {
    background: #f5f5f5;
    border-color: #ddd;
    color: #888;
  }

  .funding-status {
    white-space: nowrap;
    background: #f0f8ff;
    border: 1px solid #c9dfea;
    color: #5d8aa8;
    border-radius: 20px;
    padding: 4px 11px;
    font-size: 12px;
    font-weight: 600;
  }

  .funding-project h2 {
    font-size: 22px;
    line-height: 1.35;
    margin: 5px 0 12px;
    font-weight: 600;
  }

  .funding-project h2 a {
    color: inherit;
  }

  .funding-description {
    color: #444;
    line-height: 1.65;
    margin-bottom: 20px;
  }

  .funding-details {
    display: grid;
    grid-template-columns: minmax(0, 1fr) minmax(0, 1.6fr) minmax(0, 1fr) minmax(0, 1fr);
    gap: 15px 24px;
    border-top: 1px solid #eee;
    padding-top: 18px;
  }

  .funding-detail-label {
    display: block;
    color: #888;
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 0.6px;
    margin-bottom: 4px;
  }

  .funding-detail-value {
    font-size: 14px;
    color: #333;
  }

  .funding-amount {
    font-weight: 600;
  }

  .funding-detail--amount {
    text-align: right;
  }

  .funding-amount-total {
    display: block;
    margin-top: 2px;
    font-size: 12px;
    color: #888;
  }

  .funding-detail-label--stacked {
    margin-top: 10px;
  }


  .funding-footer {
    margin-top: 45px;
    padding: 22px;
    background: #f0f8ff;
    border: 1px solid #c9dfea;
    border-radius: 10px;
    text-align: center;
    color: #555;
    line-height: 1.6;
  }

  @media (max-width: 650px) {

    .funding-page {
      padding-left: 10px;
      padding-right: 10px;
    }

    .funding-header h1 {
      font-size: 32px;
    }

    .funding-project {
      padding: 20px;
    }

    .funding-top {
      flex-direction: column;
      gap: 8px;
    }

    .funding-details {
      grid-template-columns: 1fr;
      gap: 12px;
    }

    .funding-detail--amount {
      text-align: left;
    }

    .funding-badges {
      justify-content: flex-start;
    }
  }
</style>

<div class="funding-page">

  <div class="funding-header">


<h1>Funding</h1>


  </div>

  <section class="funding-ack" aria-labelledby="funding-ack-title">
    <h2 id="funding-ack-title">Acknowledgment</h2>
    <p>
      We thank the National Science Foundation (NSF), the National Artificial
      Intelligence Research Resource (NAIRR) Pilot, and Oakland University
      for sponsoring our research.
    </p>
    <div class="funding-ack-logos">
      <a href="https://www.nsf.gov/" target="_blank" rel="noopener" title="National Science Foundation">
        <img src="{{ '/images/sponsors/nsf.svg' | relative_url }}" alt="National Science Foundation (NSF) logo" class="funding-ack-logo funding-ack-logo--nsf">
      </a>
      <a href="https://nairrpilot.org/" target="_blank" rel="noopener" title="NAIRR Pilot">
        <img src="{{ '/images/sponsors/nairr-pilot.svg' | relative_url }}" alt="NAIRR Pilot logo" class="funding-ack-logo funding-ack-logo--nairr">
      </a>
      <a href="https://www.oakland.edu/" target="_blank" rel="noopener" title="Oakland University">
        <img src="{{ '/images/sponsors/oakland-university.png' | relative_url }}" alt="Oakland University logo" class="funding-ack-logo funding-ack-logo--ou">
      </a>
    </div>
  </section>

{% assign today = site.time | date: "%Y%m%d" | plus: 0 %}
{% assign projects = site.data.funding | sort: "start" | reverse %}
{% assign current_projects = "" | split: "" %}
{% assign completed_projects = "" | split: "" %}
{% for project in projects %}
  {% assign project_end = project.end | date: "%Y%m%d" | plus: 0 %}
  {% if project_end >= today %}
    {% assign current_projects = current_projects | push: project %}
  {% else %}
    {% assign completed_projects = completed_projects | push: project %}
  {% endif %}
{% endfor %}

  {% if current_projects.size > 0 %}
  {% for project in current_projects %}
    {% include funding-project.html project=project status="Active" %}
  {% endfor %}
  {% endif %}

  {% if completed_projects.size > 0 %}
  {% for project in completed_projects %}
    {% include funding-project.html project=project status="Completed" %}
  {% endfor %}
  {% endif %}

  <div class="funding-footer">


<strong>Research Support</strong><br>

We gratefully acknowledge the support of our funding
agencies and research partners. Their support enables
Laboratory for Software Innovation researchers and students to pursue innovative
research and develop impactful technologies.


  </div>

</div>
