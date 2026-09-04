---
layout: default
title: Honors & Awards
---

<style>
.awards-page {
  max-width: 95%;
  margin: 45px auto;
}

.awards-header {
  background: #f0f8ff;
  border: 1px solid #c9dfea;
  border-radius: 10px 10px 0 0;
  padding: 22px 25px;
  text-align: left;
}

.awards-header h1 {
  margin: 0 0 6px;
  font-size: 28px;
  font-weight: 600;
}

.awards-header p {
  margin: 0;
  color: #666;
  font-size: 15px;
}

.awards-list {
  background: #fff;
  border-left: 1px solid #c9dfea;
  border-right: 1px solid #c9dfea;
  padding: 10px 20px;
}

.award-item {
  display: grid;
  grid-template-columns: 120px 1fr;
  gap: 25px;
  padding: 24px 10px;
  border-bottom: 1px solid #e8e8e8;
  text-align: left;
}

.award-item:last-child {
  border-bottom: none;
}

.award-date {
  text-align: right;
  color: #5d8aa8;
  line-height: 1.15;
}

.award-date .month {
  display: block;
  font-size: 11px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.7px;
}

.award-date .day {
  display: block;
  font-size: 25px;
  font-weight: 700;
}

.award-date .year {
  display: block;
  font-size: 11px;
  color: #888;
  margin-top: 2px;
}

.award-content {
  padding: 0 5px;
}

.award-title {
  margin: 0 0 5px;
  font-size: 19px;
  font-weight: 600;
}

.award-recipient {
  margin: 0 0 3px;
  color: #5d8aa8;
  font-size: 14px;
  font-weight: 600;
}

.award-organization {
  margin: 0 0 10px;
  color: #777;
  font-size: 14px;
}

.award-description {
  margin: 0;
  line-height: 1.6;
  font-size: 15px;
}

.award-link {
  display: inline-block;
  margin-top: 10px;
  color: #5d8aa8;
  font-size: 14px;
  text-decoration: none;
}

.award-link:hover {
  text-decoration: underline;
}

.awards-footer {
  background: #f0f8ff;
  border: 1px solid #c9dfea;
  border-top: none;
  border-radius: 0 0 10px 10px;
  padding: 16px;
  text-align: center;
}

@media (max-width: 600px) {
  .award-item {
    grid-template-columns: 1fr;
    gap: 10px;
  }

  .award-date {
    text-align: left;
  }
}
</style>

<div class="awards-page">

  <div class="awards-header">
    <h1>Honors & Awards</h1>
    <p>Recognizing the achievements and contributions of our laboratory members.</p>
  </div>

  <div class="awards-list">

    {% assign awards = site.data.awards | sort: "date" | reverse %}

    {% for award in awards %}
    <article class="award-item">

      <div class="award-date">
        <span class="month">{{ award.date | date: "%B" }}</span>
        <span class="day">{{ award.date | date: "%-d" }}</span>
        <span class="year">{{ award.date | date: "%Y" }}</span>
      </div>

      <div class="award-content">

        <h2 class="award-title">
          {{ award.title }}
        </h2>

        <p class="award-recipient">
          {{ award.recipient }}
        </p>

        <p class="award-organization">
          {{ award.organization }}
        </p>

        <p class="award-description">
          {{ award.description }}
        </p>

        {% if award.link %}
        <a class="award-link" href="{{ award.link }}" target="_blank" rel="noopener">
          Award Details →
        </a>
        {% endif %}

      </div>

    </article>
    {% endfor %}

  </div>

  <div class="awards-footer">
    <span>Honors and achievements of the Laboratory for Software Innovation</span>
  </div>

</div>