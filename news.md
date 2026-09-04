---

layout: page
title: News
permalink: /news/
---

<style>
  .news-page {
    max-width: 1000px;
    margin: 0 auto;
    padding: 20px 15px 60px;
  }

  .news-header {
    text-align: center;
    margin-bottom: 50px;
  }

  .news-header h1 {
    font-size: 38px;
    font-weight: 600;
    margin-bottom: 12px;
  }

  .news-header p {
    color: #666;
    font-size: 17px;
    margin: 0;
  }

  .news-list {
    position: relative;
  }

  .news-item {
    display: grid;
    grid-template-columns: 150px 1fr;
    gap: 30px;
    margin-bottom: 25px;
  }

  .news-date {
    text-align: right;
    padding-top: 20px;
    color: #5d8aa8;
  }

  .news-date .month {
    display: block;
    font-size: 14px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1px;
  }

  .news-date .day {
    display: block;
    font-size: 32px;
    font-weight: 700;
    line-height: 1.1;
  }

  .news-date .year {
    display: block;
    font-size: 13px;
    color: #888;
    margin-top: 3px;
  }

  .news-card {
    background: #fff;
    border: 1px solid #e5e5e5;
    border-radius: 10px;
    padding: 22px 25px;
    box-shadow: 0 2px 6px rgba(0, 0, 0, 0.04);
    transition: all 0.2s ease;
  }

  .news-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 5px 15px rgba(0, 0, 0, 0.08);
    border-color: #c7dce8;
  }

  .news-card p {
    margin: 0;
    line-height: 1.65;
    font-size: 16px;
    color: #333;
  }

  .news-paper {
    font-family: Georgia, "Times New Roman", Times, serif;
    font-style: italic;
    font-weight: 600;
    color: #1f3a4d;
  }

  .news-card a {
    color: #337ab7;
  }

  .news-year {
    margin: 50px 0 25px;
    display: flex;
    align-items: center;
    gap: 15px;
  }

  .news-year h2 {
    margin: 0;
    font-size: 22px;
    font-weight: 600;
    color: #555;
  }

  .news-year-line {
    flex: 1;
    height: 1px;
    background: #e5e5e5;
  }

  @media (max-width: 650px) {

    .news-page {
      padding-left: 10px;
      padding-right: 10px;
    }

    .news-header h1 {
      font-size: 32px;
    }

    .news-item {
      grid-template-columns: 1fr;
      gap: 8px;
      margin-bottom: 20px;
    }

    .news-date {
      text-align: left;
      padding-top: 0;
      padding-left: 5px;
    }

    .news-date .month,
    .news-date .day,
    .news-date .year {
      display: inline;
      font-size: 14px;
      margin-right: 4px;
    }

    .news-date .day {
      font-size: 16px;
    }

    .news-card {
      padding: 18px 20px;
    }
  }
</style>

<div class="news-page">

  <div class="news-header">
    <h1>News</h1>
    <p>
      Latest news, announcements, achievements, and research updates
      from the Laboratory for Software Innovation.
    </p>
  </div>

  <div class="news-list">

{% assign news_items = site.data.news | sort: "date" | reverse %}
{% assign current_year = "" %}

{% for new in news_items %}

  {% assign news_year = new.date | date: "%Y" %}

  {% if news_year != current_year %}

    {% if current_year != "" %}
      </div>
    {% endif %}

    <div class="news-year">
      <h2>{{ news_year }}</h2>
      <div class="news-year-line"></div>
    </div>

    <div class="news-year-items">

    {% assign current_year = news_year %}

  {% endif %}


  <article class="news-item">

    <div class="news-date">
      <span class="month">
        {{ new.date | date: "%B" }}
      </span>

      <span class="day">
        {{ new.date | date: "%-d" }}
      </span>

      <span class="year">
        {{ new.date | date: "%Y" }}
      </span>
    </div>


    <div class="news-card">
      <p>
        {% if new.paper %}<cite class="news-paper">{{ new.paper }}</cite> {% endif %}{{ new.details }}
      </p>
    </div>

  </article>

{% endfor %}

{% if current_year != "" %}
  </div>
{% endif %}

  </div>

</div>
