---

title: People

permalink: /people/

---

### Lab Members

The **Laboratory for Software Innovation (LSI)** at Oakland University is led by **Dr. Mohammad Wardat**. Our lab brings together researchers interested in software engineering, artificial intelligence, machine learning, and intelligent software systems.

### Principal Investigator

<div class="content list people">

  <div class="list-item-people">
    <p class="list-post-title">
      {% assign profile = site.people | where: "name", "Mohammad Wardat" | first %}
      {% if profile.avatar %}
        <a href="{{ site.baseurl }}{{ profile.url }}">
          <img class="profile-thumbnail" src="{{site.baseurl}}/images/people/{{profile.avatar}}">
        </a>
      {% endif %}
      <a class="name" href="{{ site.baseurl }}{{ profile.url }}">Dr. Mohammad Wardat</a>
    </p>
  </div>

</div>

<hr>

### Graduate Students

<div class="content list people">

  <div class="list-item-people">
    <p class="list-post-title">
      {% assign profile = site.people | where: "name", "Muhammad Anas Raza" | first %}
      {% if profile.avatar %}
        <a href="{{ site.baseurl }}{{ profile.url }}">
          <img class="profile-thumbnail" src="{{site.baseurl}}/images/people/{{profile.avatar}}">
        </a>
      {% endif %}
      <a class="name" href="{{ site.baseurl }}{{ profile.url }}">Muhammad Anas Raza</a>
    </p>
  </div>

  <div class="list-item-people">
    <p class="list-post-title">
      {% assign profile = site.people | where: "name", "Niful Islam" | first %}
      {% if profile.avatar %}
        <a href="{{ site.baseurl }}{{ profile.url }}">
          <img class="profile-thumbnail" src="{{site.baseurl}}/images/people/{{profile.avatar}}">
        </a>
      {% endif %}
      <a class="name" href="{{ site.baseurl }}{{ profile.url }}">Niful Islam</a>
    </p>
  </div>

</div>
