---

layout: default
title: Teaching
---

<style>
.teaching-page {
  max-width: 95%;
  margin: 45px auto;
}

.teaching-header {
  background: #f0f8ff;
  border: 1px solid #c9dfea;
  border-radius: 10px 10px 0 0;
  padding: 22px 25px;
  text-align: left;
}

.teaching-header h1 {
  margin: 0 0 6px;
  font-size: 28px;
  font-weight: 600;
}

.teaching-header p {
  margin: 0;
  color: #666;
  font-size: 15px;
}

.teaching-list {
  background: #fff;
  border: 1px solid #c9dfea;
  border-top: none;
  border-radius: 0 0 10px 10px;
  padding: 10px 20px;
}

.course-item {
  padding: 25px 10px;
  border-bottom: 1px solid #e8e8e8;
  text-align: left;
}

.course-item:last-child {
  border-bottom: none;
}

.course-top {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 20px;
}

.course-code {
  color: #5d8aa8;
  font-size: 14px;
  font-weight: 700;
  letter-spacing: 0.4px;
  margin-bottom: 4px;
}

.course-title {
  margin: 0;
  font-size: 20px;
  font-weight: 600;
}

.course-ta {
  margin-top: 6px;
  color: #666;
  font-size: 14px;
}

.course-ta i {
  color: #5d8aa8;
  margin-right: 4px;
}

.course-semester {
  white-space: normal;
  background: #f0f8ff;
  border: 1px solid #c9dfea;
  border-radius: 5px;
  padding: 6px 10px;
  color: #5d8aa8;
  font-size: 13px;
  font-weight: 600;
  text-align: center;
  line-height: 1.5;
  flex-shrink: 0;
}

@media (max-width: 600px) {
  .teaching-page {
    max-width: 95%;
    margin: 25px auto;
  }

  .course-top {
    flex-direction: column;
    gap: 8px;
  }

  .course-semester {
    text-align: left;
  }
}
</style>

<div class="teaching-page">

  <div class="teaching-header">
    <h1>Teaching</h1>
    <p>Courses taught by members of the Laboratory for Software Innovation.</p>
  </div>

  <div class="teaching-list">


{% for course in site.data.teaching %}
<article class="course-item">
  <div class="course-top">
    <div>
      <div class="course-code">{{ course.code }}</div>
      <h2 class="course-title">{{ course.title }}</h2>
      {% if course.ta %}
      <div class="course-ta">
        <i class="fas fa-user-graduate" aria-hidden="true"></i>
        Teaching Assistant: {{ course.ta }}
      </div>
      {% endif %}
    </div>

    <div class="course-semester">
      {{ course.semesters | join: " &bull; " }}
    </div>
  </div>
</article>
{% endfor %}

  </div>


</div>
