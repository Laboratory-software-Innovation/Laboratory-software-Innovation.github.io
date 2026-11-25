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

  /* Full-size viewer */
  .gallery-lightbox {
    max-width: min(1100px, 94vw);
    max-height: 94vh;
    padding: 0;
    border: 0;
    border-radius: 10px;
    background: #111;
    overflow: hidden;
  }

  .gallery-lightbox::backdrop {
    background: rgba(0, 0, 0, 0.8);
  }

  .gallery-lightbox img {
    display: block;
    max-width: 100%;
    max-height: calc(94vh - 70px);
    margin: 0 auto;
    border-radius: 0;
  }

  .gallery-lightbox-caption {
    padding: 12px 50px 14px 18px;
    color: #ddd;
    font-size: 14px;
    line-height: 1.5;
  }

  .gallery-lightbox-caption:empty {
    display: none;
  }

  .gallery-lightbox-caption a {
    color: #9cc3dd;
  }

  .gallery-lightbox-close {
    position: absolute;
    top: 8px;
    right: 10px;
    width: 36px;
    height: 36px;
    border: 0;
    border-radius: 50%;
    background: rgba(0, 0, 0, 0.55);
    color: #fff;
    font-size: 22px;
    line-height: 36px;
    cursor: pointer;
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
  <button type="button" class="gallery-lightbox-close" aria-label="Close">&times;</button>
  <img src="" alt="">
  <div class="gallery-lightbox-caption"></div>
</dialog>

<script>
  (function () {
    var box = document.getElementById('gallery-lightbox');
    if (!box || typeof box.showModal !== 'function') return;
    var img = box.querySelector('img');
    var cap = box.querySelector('.gallery-lightbox-caption');

    document.querySelectorAll('.gallery-image-container').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var thumb = btn.querySelector('img');
        var fig = btn.closest('.gallery-item');
        var text = fig.querySelector('.gallery-caption p');
        img.src = btn.getAttribute('data-full');
        img.alt = thumb.alt;
        cap.innerHTML = text ? text.innerHTML : '';
        box.showModal();
      });
    });

    box.querySelector('.gallery-lightbox-close').addEventListener('click', function () { box.close(); });
    box.addEventListener('click', function (e) { if (e.target === box) box.close(); });
  })();
</script>
