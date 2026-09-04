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
    margin-bottom: 45px;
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

  .gallery-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 22px;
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
    overflow: hidden;
    height: 220px;
  }

  .gallery-image {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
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

  .gallery-caption p {
    margin: 0;
    color: #444;
    font-size: 14px;
    line-height: 1.5;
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

<p>
  A collection of memories, milestones, events, and moments
  from the Laboratory for Software Innovation.
</p>


  </div>

  <div class="gallery-grid">


{% assign memories = site.data.memories | sort: "date" | reverse %}

{% for memory in memories %}

  <figure class="gallery-item">

    <div class="gallery-image-container">

      <img
        class="gallery-image"
        src="{{ memory.image | relative_url }}"
        alt="{{ memory.caption }}"
        loading="lazy"
      >

    </div>

    <figcaption class="gallery-caption">

      <div class="gallery-date">
        {{ memory.date | date: "%B %-d, %Y" }}
      </div>

      <p>
        {{ memory.caption }}
      </p>

    </figcaption>

  </figure>

{% endfor %}


  </div>

</div>
