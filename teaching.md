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
  border-left: 1px solid #c9dfea;
  border-right: 1px solid #c9dfea;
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

.course-semester {
  white-space: nowrap;
  background: #f0f8ff;
  border: 1px solid #c9dfea;
  border-radius: 5px;
  padding: 6px 10px;
  color: #5d8aa8;
  font-size: 13px;
  font-weight: 600;
}

.course-instructor {
  margin: 10px 0 5px;
  font-size: 14px;
  color: #555;
}

.course-description {
  margin: 8px 0 0;
  font-size: 15px;
  line-height: 1.6;
  color: #444;
}

.course-link {
  display: inline-block;
  margin-top: 10px;
  color: #5d8aa8;
  font-size: 14px;
  text-decoration: none;
}

.course-link:hover {
  text-decoration: underline;
}

.teaching-footer {
  background: #f0f8ff;
  border: 1px solid #c9dfea;
  border-top: none;
  border-radius: 0 0 10px 10px;
  padding: 16px;
  text-align: center;
  color: #666;
  font-size: 14px;
}

@media (max-width: 600px) {
  .course-top {
    flex-direction: column;
    gap: 8px;
  }

  .course-semester {
    white-space: normal;
  }
}
</style>

```html
<div class="teaching-page">

  <div class="teaching-header">
    <h1>Teaching</h1>
    <p>Courses taught by members of the Laboratory for Software Innovation.</p>
  </div>

  <div class="teaching-list">

    <!-- CSI-2300 -->
    <article class="course-item">
      <div class="course-top">
        <div>
          <div class="course-code">CSI-2300</div>
          <h2 class="course-title">Object Oriented Computing I</h2>
        </div>
        <div class="course-semester">Winter 2026</div>
      </div>
    </article>

    <!-- CSI-4370/5370 -->
    <article class="course-item">
      <div class="course-top">
        <div>
          <div class="course-code">CSI-4370/5370</div>
          <h2 class="course-title">Software Verification and Testing</h2>
        </div>
        <div class="course-semester">Winter 2026</div>
      </div>
    </article>

    <!-- CSI-2300 -->
    <article class="course-item">
      <div class="course-top">
        <div>
          <div class="course-code">CSI-2300</div>
          <h2 class="course-title">Object Oriented Computing I</h2>
        </div>
        <div class="course-semester">Fall 2025</div>
      </div>
    </article>

    <!-- CSI-4170/5170 -->
    <article class="course-item">
      <div class="course-top">
        <div>
          <div class="course-code">CSI-4170/5170</div>
          <h2 class="course-title">Machine Learning</h2>
        </div>
        <div class="course-semester">Fall 2025</div>
      </div>
    </article>

    <!-- CSI-8999 -->
    <article class="course-item">
      <div class="course-top">
        <div>
          <div class="course-code">CSI-8999</div>
          <h2 class="course-title">Doctoral Dissertation Research</h2>
        </div>
        <div class="course-semester">Fall 2025</div>
      </div>
    </article>

    <!-- CSI-4370/5370 -->
    <article class="course-item">
      <div class="course-top">
        <div>
          <div class="course-code">CSI-4370/5370</div>
          <h2 class="course-title">Software Verification and Testing</h2>
        </div>
        <div class="course-semester">Winter 2025</div>
      </div>
    </article>

    <!-- CSI-7970 -->
    <article class="course-item">
      <div class="course-top">
        <div>
          <div class="course-code">CSI-7970</div>
          <h2 class="course-title">Independent Study</h2>
        </div>
        <div class="course-semester">Winter 2025</div>
      </div>
    </article>

    <!-- CSI-8999 -->
    <article class="course-item">
      <div class="course-top">
        <div>
          <div class="course-code">CSI-8999</div>
          <h2 class="course-title">Doctoral Dissertation Research</h2>
        </div>
        <div class="course-semester">Winter 2025</div>
      </div>
    </article>

    <!-- CSI-4170/5170 -->
    <article class="course-item">
      <div class="course-top">
        <div>
          <div class="course-code">CSI-4170/5170</div>
          <h2 class="course-title">Machine Learning</h2>
        </div>
        <div class="course-semester">Fall 2024</div>
      </div>
    </article>

    <!-- CSI-7970 -->
    <article class="course-item">
      <div class="course-top">
        <div>
          <div class="course-code">CSI-7970</div>
          <h2 class="course-title">Independent Study</h2>
        </div>
        <div class="course-semester">Fall 2024</div>
      </div>
    </article>

    <!-- CSI-4370/5370 -->
    <article class="course-item">
      <div class="course-top">
        <div>
          <div class="course-code">CSI-4370/5370</div>
          <h2 class="course-title">Software Verification and Testing</h2>
        </div>
        <div class="course-semester">Winter 2024</div>
      </div>
    </article>

    <!-- CSI-1420 -->
    <article class="course-item">
      <div class="course-top">
        <div>
          <div class="course-code">CSI-1420</div>
          <h2 class="course-title">Intro to C Programming &amp; Unix</h2>
        </div>
        <div class="course-semester">Fall 2023</div>
      </div>
    </article>

  </div>

  <div class="teaching-footer">
    Courses and teaching activities of the Laboratory for Software Innovation
  </div>

</div>
```
