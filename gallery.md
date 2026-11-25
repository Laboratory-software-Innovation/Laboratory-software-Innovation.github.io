---
layout: page
title: Gallery
permalink: /gallery/
---

<style>
  .gallery-page {
    max-width: 1050px;
    margin: 0 auto;
    padding: 20px 15px 60px;
  }

  .gallery-header {
    text-align: center;
    margin-bottom: 30px;
  }

  .gallery-header h1 {
    font-size: 38px;
    font-weight: 600;
    margin-bottom: 12px;
  }

  .gallery-header p {
    color: #666;
    font-size: 17px;
    line-height: 1.6;
    max-width: 750px;
    margin: 0 auto;
  }

  .gallery-group {
    margin-bottom: 45px;
  }

  .gallery-group-title {
    font-size: 22px;
    font-weight: 600;
    color: #333;
    margin: 0 0 18px;
    padding-bottom: 10px;
    border-bottom: 2px solid #e2e8ec;
  }

  .gallery-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 22px;
    align-items: start;
  }

  .gallery-item {
    margin: 0;
    background: #fff;
    border: 1px solid #e2e8ec;
    border-radius: 10px;
    overflow: hidden;
    box-shadow: 0 2px 6px rgba(0, 0, 0, 0.04);
    transition: all 0.25s ease;
  }

  .gallery-item:hover {
    transform: translateY(-3px);
    box-shadow: 0 7px 18px rgba(0, 0, 0, 0.10);
  }

  .gallery-image-container {
    display: block;
    width: 100%;
    overflow: hidden;
    height: 220px;
    padding: 0;
    border: 0;
    background: #eef2f5;
    cursor: zoom-in;
  }

  .gallery-image-container:focus-visible {
    outline: 3px solid #5d8aa8;
    outline-offset: -3px;
  }

  .gallery-image {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
    margin: 0;
    border-radius: 0;
    transition: transform 0.3s ease;
  }

  .gallery-item:hover .gallery-image {
    transform: scale(1.04);
  }

  .gallery-caption {
    padding: 15px 17px 17px;
  }

  .gallery-date {
    color: #5d8aa8;
    font-size: 11px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.6px;
    margin-bottom: 6px;
  }

  .gallery-caption a {
    color: #5d8aa8;
    font-weight: 600;
  }

  .gallery-caption p {
    margin: 0;
    color: #444;
    font-size: 14px;
    line-height: 1.5;
  }

  /* Full-screen viewer */
  .gallery-lightbox {
    width: 100vw;
    height: 100vh;
    height: 100dvh;
    max-width: 100vw;
    max-height: 100vh;
    max-height: 100dvh;
    margin: 0;
    padding: 0;
    border: 0;
    background: rgba(10, 12, 16, 0.97);
    color: #eee;
    font-family: 'Open Sans', sans-serif;
    overflow: hidden;
  }

  .gallery-lightbox[open] {
    display: grid;
    grid-template-rows: auto minmax(0, 1fr) auto;
  }

  .gallery-lightbox::backdrop {
    background: rgba(0, 0, 0, 0.9);
  }

  .gallery-lightbox-bar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    padding: 12px 16px;
    font-size: 14px;
    color: #bbb;
  }

  .gallery-lightbox-counter strong {
    color: #fff;
    font-weight: 600;
    margin-right: 8px;
  }

  .gallery-lightbox-stage {
    position: relative;
    display: flex;
    align-items: center;
    justify-content: center;
    min-height: 0;
    padding: 0 72px;
    touch-action: pan-y;
  }

  .gallery-lightbox-stage img {
    display: block;
    max-width: 100%;
    max-height: 100%;
    margin: 0;
    border-radius: 4px;
    object-fit: contain;
    user-select: none;
    -webkit-user-drag: none;
  }

  .gallery-lightbox-caption {
    padding: 12px 20px 18px;
    max-width: 900px;
    margin: 0 auto;
    text-align: center;
    color: #ddd;
    font-size: 15px;
    line-height: 1.5;
  }

  .gallery-lightbox-caption a {
    color: #9cc3dd;
  }

  .gallery-lightbox button {
    border: 0;
    color: #fff;
    background: rgba(255, 255, 255, 0.12);
    cursor: pointer;
    transition: background 0.15s ease;
  }

  .gallery-lightbox button:hover,
  .gallery-lightbox button:focus-visible {
    background: rgba(255, 255, 255, 0.28);
  }

  .gallery-lightbox button:focus-visible {
    outline: 2px solid #9cc3dd;
    outline-offset: 2px;
  }

  .gallery-lightbox-close {
    width: 40px;
    height: 40px;
    border-radius: 50%;
    font-size: 24px;
    line-height: 40px;
  }

  .gallery-lightbox-nav {
    position: absolute;
    top: 50%;
    transform: translateY(-50%);
    width: 52px;
    height: 52px;
    border-radius: 50%;
    font-size: 20px;
  }

  .gallery-lightbox-prev { left: 12px; }
  .gallery-lightbox-next { right: 12px; }

  @media (max-width: 650px) {
    .gallery-lightbox-stage {
      padding: 0 8px;
    }

    .gallery-lightbox-nav {
      top: auto;
      bottom: 10px;
      transform: none;
      width: 44px;
      height: 44px;
      background: rgba(0, 0, 0, 0.55);
    }
  }

  @media (max-width: 850px) {
    .gallery-grid {
      grid-template-columns: repeat(2, 1fr);
    }
  }

  @media (max-width: 550px) {
    .gallery-page {
      padding-left: 10px;
      padding-right: 10px;
    }

    .gallery-header h1 {
      font-size: 32px;
    }

    .gallery-grid {
      grid-template-columns: 1fr;
      gap: 18px;
    }

    .gallery-image-container {
      height: 240px;
    }
  }
</style>

<div class="gallery-page">

  <div class="gallery-header">


<h1>Gallery</h1>



  </div>

{% comment %}
  Every image in images/gallery/ is shown. Captions come from _data/memories.yml
  (matched by path inside images/gallery/, e.g. "ICMLA-26/1.JPG"). Listed photos
  come first, in file order; the rest follow alphabetically by path.

  Photos are grouped under a heading: the entry's `event` if set, otherwise the
  subfolder name (e.g. "ICMLA-26" -> "ICMLA 26"), otherwise "More Photos".
  Entries with `hide: true` are left off the page.
  A new heading starts whenever the group changes, so keep an event's entries together.
{% endcomment %}
{% assign gallery_files = "" | split: "" %}
{% for f in site.static_files %}
  {% if f.path contains "/images/gallery/" %}
    {% assign ext = f.extname | downcase %}
    {% if ext == ".jpg" or ext == ".jpeg" or ext == ".png" or ext == ".webp" or ext == ".gif" %}
      {% assign gallery_files = gallery_files | push: f %}
    {% endif %}
  {% endif %}
{% endfor %}
{% assign gallery_files = gallery_files | sort: "path" %}

{% assign ordered = "" | split: "" %}
{% assign listed_names = "" | split: "" %}
{% for m in site.data.memories %}
  {% assign full_path = "/images/gallery/" | append: m.file %}
  {% assign hit = gallery_files | where: "path", full_path | first %}
  {% if hit %}
    {% unless m.hide %}
      {% assign ordered = ordered | push: hit %}
    {% endunless %}
    {% assign listed_names = listed_names | push: full_path %}
  {% endif %}
{% endfor %}
{% for f in gallery_files %}
  {% unless listed_names contains f.path %}
    {% assign ordered = ordered | push: f %}
  {% endunless %}
{% endfor %}

{% assign current_group = "" %}
{% for f in ordered %}
  {% assign rel_path = f.path | remove_first: "/images/gallery/" %}
  {% assign memory = site.data.memories | where: "file", rel_path | first %}
  {% assign caption_html = memory.caption | markdownify | remove: "<p>" | remove: "</p>" | strip %}
  {% if memory.alt %}
    {% assign alt_text = memory.alt %}
  {% elsif memory.caption %}
    {% assign alt_text = memory.caption | markdownify | strip_html | strip %}
  {% else %}
    {% assign alt_text = f.basename | replace: "-", " " | replace: "_", " " %}
  {% endif %}

  {% if memory.event %}
    {% assign group = memory.event %}
  {% elsif rel_path contains "/" %}
    {% assign group = rel_path | split: "/" | first | replace: "-", " " | replace: "_", " " %}
  {% else %}
    {% assign group = "More Photos" %}
  {% endif %}

  {% if group != current_group %}
    {% unless forloop.first %}
    </div>
  </section>
    {% endunless %}
  <section class="gallery-group">
    <h2 class="gallery-group-title">{{ group }}</h2>
    <div class="gallery-grid">
    {% assign current_group = group %}
  {% endif %}

  <figure class="gallery-item">

    <button type="button" class="gallery-image-container" data-full="{{ f.path | relative_url | uri_escape }}" aria-label="View full size: {{ alt_text | escape }}">
      <img
        class="gallery-image"
        src="{{ f.path | relative_url | uri_escape }}"
        alt="{{ alt_text | escape }}"
        loading="lazy"
      >
    </button>

    {% if memory.date or memory.caption %}
    <figcaption class="gallery-caption">
      {% if memory.date %}
      <div class="gallery-date">
        {{ memory.date | date: "%B %-d, %Y" }}
      </div>
      {% endif %}
      {% if memory.caption %}
      <p>{{ caption_html }}</p>
      {% endif %}
    </figcaption>
    {% endif %}

  </figure>


  {% if forloop.last %}
    </div>
  </section>
  {% endif %}

{% endfor %}

</div>

<dialog class="gallery-lightbox" id="gallery-lightbox" aria-label="Photo viewer">
  <div class="gallery-lightbox-bar">
    <div class="gallery-lightbox-counter" aria-live="polite"></div>
    <button type="button" class="gallery-lightbox-close" aria-label="Close (Esc)">&times;</button>
  </div>
  <div class="gallery-lightbox-stage">
    <button type="button" class="gallery-lightbox-nav gallery-lightbox-prev" aria-label="Previous photo (Left arrow)"><i class="fas fa-chevron-left" aria-hidden="true"></i></button>
    <img src="" alt="">
    <button type="button" class="gallery-lightbox-nav gallery-lightbox-next" aria-label="Next photo (Right arrow)"><i class="fas fa-chevron-right" aria-hidden="true"></i></button>
  </div>
  <div class="gallery-lightbox-caption"></div>
</dialog>

<script>
  (function () {
    var box = document.getElementById('gallery-lightbox');
    if (!box || typeof box.showModal !== 'function') return;

    var img = box.querySelector('.gallery-lightbox-stage img');
    var stage = box.querySelector('.gallery-lightbox-stage');
    var cap = box.querySelector('.gallery-lightbox-caption');
    var counter = box.querySelector('.gallery-lightbox-counter');
    var prevBtn = box.querySelector('.gallery-lightbox-prev');
    var nextBtn = box.querySelector('.gallery-lightbox-next');
    var opener = null;

    // One slide per photo, in page order.
    var slides = Array.prototype.map.call(document.querySelectorAll('.gallery-image-container'), function (btn) {
      var fig = btn.closest('.gallery-item');
      var text = fig.querySelector('.gallery-caption p');
      var group = btn.closest('.gallery-group');
      var title = group ? group.querySelector('.gallery-group-title') : null;
      return {
        button: btn,
        src: btn.getAttribute('data-full'),
        alt: btn.querySelector('img').alt,
        caption: text ? text.innerHTML : '',
        group: title ? title.textContent.trim() : ''
      };
    });
    var current = 0;

    function preload(i) {
      var s = slides[(i + slides.length) % slides.length];
      if (s) { var im = new Image(); im.src = s.src; }
    }

    function show(i) {
      current = (i + slides.length) % slides.length;
      var s = slides[current];
      img.src = s.src;
      img.alt = s.alt;
      cap.innerHTML = s.caption;
      counter.innerHTML = '<strong>' + (current + 1) + ' / ' + slides.length + '</strong>' +
        (s.group ? s.group.replace(/[&<>"]/g, function (c) { return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]; }) : '');
      preload(current + 1);
      preload(current - 1);
    }

    function next() { show(current + 1); }
    function prev() { show(current - 1); }

    var single = slides.length < 2;
    prevBtn.hidden = single;
    nextBtn.hidden = single;

    slides.forEach(function (s, i) {
      s.button.addEventListener('click', function () {
        opener = s.button;
        show(i);
        box.showModal();
        nextBtn.focus();
      });
    });

    nextBtn.addEventListener('click', next);
    prevBtn.addEventListener('click', prev);
    box.querySelector('.gallery-lightbox-close').addEventListener('click', function () { box.close(); });

    // Clicking the dark area around the photo closes the viewer.
    box.addEventListener('click', function (e) {
      if (e.target === box || e.target === stage) box.close();
    });

    // Return focus to the photo that was opened.
    box.addEventListener('close', function () {
      if (opener) opener.focus();
    });

    // Keyboard: arrows to move, Home/End for first/last. Esc closes (built into <dialog>).
    box.addEventListener('keydown', function (e) {
      if (single) return;
      if (e.key === 'ArrowRight') { e.preventDefault(); next(); }
      else if (e.key === 'ArrowLeft') { e.preventDefault(); prev(); }
      else if (e.key === 'Home') { e.preventDefault(); show(0); }
      else if (e.key === 'End') { e.preventDefault(); show(slides.length - 1); }
    });

    // Touch: swipe left/right.
    var startX = null, startY = null;
    stage.addEventListener('touchstart', function (e) {
      if (e.touches.length !== 1) return;
      startX = e.touches[0].clientX;
      startY = e.touches[0].clientY;
    }, { passive: true });
    stage.addEventListener('touchend', function (e) {
      if (startX === null || single) return;
      var dx = e.changedTouches[0].clientX - startX;
      var dy = e.changedTouches[0].clientY - startY;
      if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy)) { dx < 0 ? next() : prev(); }
      startX = null;
    });
  })();
</script>
