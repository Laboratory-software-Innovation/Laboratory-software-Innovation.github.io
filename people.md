---

title: People

permalink: /people/
page_class: people-page

---

<h1 class="team-page-title">People</h1>

<p class="team-intro">
The <b>Laboratory for Software Innovation (LSI)</b> at Oakland University is led by <b>Dr. Mohammad Wardat</b>. Our lab brings together researchers interested in software engineering, artificial intelligence, machine learning, and intelligent software systems.
</p>

{% for section in site.data.people %}
<h2 class="team-section-title" id="{{ section.anchor }}">{{ section.section }}</h2>

<div class="team-list">
  {% for group in section.groups %}
    {% if group.year %}<h3 class="team-year">{{ group.year }}</h3>{% endif %}
    <div class="row">
      {% for member in group.members %}
        {% include person-card.html
          name=member.name
          role=member.role
          image=member.image
          url=member.url
          initials=member.initials
          twitter=member.twitter
          linkedin=member.linkedin
          github=member.github
          website=member.website
          scholar=member.scholar
          orcid=member.orcid
          researchgate=member.researchgate
          email=member.email
        %}
      {% endfor %}
    </div>
  {% endfor %}
</div>
{% endfor %}