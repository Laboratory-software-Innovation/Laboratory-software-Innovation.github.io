---
title: Publication
permalink: /publication/
---

<div class="pub-page">

  <header class="pub-masthead">
    <h1>Publications</h1>
    <p class="pub-intro">A running record of the lab's work — mostly on finding and fixing faults in deep learning programs and LLM‑based agents, plus a few earlier papers on code generation and distributed systems.</p>
    <div class="pub-search">
      <input type="text" id="pub-filter" placeholder="Filter by title, author, or venue" aria-label="Filter publications">
      <span class="pub-count" id="pub-count" aria-live="polite"></span>
    </div>
  </header>

  <div class="pub-log" id="pub-log">
    {% for group in site.data.publications %}
    <section class="pub-year-group">
      <div class="pub-year-rail">
        <span class="pub-year-num">{{ group.year }}</span>
      </div>
      <ul class="pub-entries">
        {% for paper in group.papers %}
        <li class="pub-entry" data-search="{{ paper.title | downcase }} {{ paper.authors | downcase }} {{ paper.venue | downcase }}">
          <a class="pub-title" href="{{ paper.link }}" target="_blank" rel="noopener">{{ paper.title }}</a>
          <p class="pub-authors">{{ paper.authors | replace: 'M Wardat', '<strong>M Wardat</strong>' }}</p>
          <p class="pub-venue">{{ paper.venue }}</p>
        </li>
        {% endfor %}
      </ul>
    </section>
    {% endfor %}
  </div>

  <p class="pub-empty" id="pub-empty" hidden>Nothing matches “<span id="pub-empty-term"></span>.”</p>

</div>

<style>
.pub-page {
  --pub-bg: #F6F5F1;
  --pub-ink: #16181D;
  --pub-muted: #5F5D56;
  --pub-line: #DEDCD3;
  --pub-accent: #2E6F52;
  --pub-accent-wash: #E4EDE8;

  background: var(--pub-bg);
  color: var(--pub-ink);
  padding: 3.5rem 1.5rem 5rem;
  margin: -1px 0 0;
}

.pub-page * { box-sizing: border-box; }

.pub-masthead {
  max-width: 44rem;
  margin: 0 auto 3.5rem;
}

.pub-masthead h1 {
  font-family: "Source Serif 4", "Iowan Old Style", Georgia, serif;
  font-weight: 600;
  font-size: clamp(2.1rem, 4vw, 2.75rem);
  line-height: 1.1;
  letter-spacing: -0.01em;
  margin: 0 0 0.85rem;
  color: var(--pub-ink);
}

.pub-intro {
  font-family: "IBM Plex Sans", -apple-system, sans-serif;
  font-size: 1.05rem;
  line-height: 1.6;
  color: var(--pub-muted);
  max-width: 38rem;
  margin: 0 0 1.75rem;
}

.pub-search {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  border-bottom: 1.5px solid var(--pub-ink);
  padding-bottom: 0.55rem;
}

.pub-search input {
  flex: 1;
  border: none;
  background: transparent;
  font-family: "IBM Plex Sans", sans-serif;
  font-size: 1rem;
  color: var(--pub-ink);
  outline: none;
  padding: 0.2rem 0;
}

.pub-search input::placeholder { color: #98958A; }

.pub-count {
  font-family: "IBM Plex Mono", ui-monospace, monospace;
  font-size: 0.8rem;
  color: var(--pub-muted);
  white-space: nowrap;
}

.pub-log {
  max-width: 50rem;
  margin: 0 auto;
}

.pub-year-group {
  display: grid;
  grid-template-columns: 5.5rem 1fr;
  gap: 1.5rem;
  border-top: 1px solid var(--pub-line);
  padding-top: 1.75rem;
  margin-top: 1.75rem;
}

.pub-year-group:first-child {
  border-top: none;
  margin-top: 0;
}

.pub-year-rail {
  position: sticky;
  top: 1.5rem;
  align-self: start;
}

.pub-year-num {
  font-family: "IBM Plex Mono", ui-monospace, monospace;
  font-size: 1.15rem;
  font-weight: 500;
  color: var(--pub-accent);
}

.pub-entries {
  list-style: none;
  margin: 0;
  padding: 0;
}

.pub-entry {
  padding: 0 0 1.5rem;
  border-bottom: 1px solid var(--pub-line);
  margin-bottom: 1.5rem;
}

.pub-entry:last-child {
  border-bottom: none;
  margin-bottom: 0;
  padding-bottom: 0;
}

.pub-title {
  display: block;
  font-family: "Source Serif 4", Georgia, serif;
  font-size: 1.15rem;
  line-height: 1.4;
  font-weight: 500;
  color: var(--pub-ink);
  text-decoration: none;
  margin-bottom: 0.4rem;
}

.pub-title:hover,
.pub-title:focus-visible {
  color: var(--pub-accent);
  text-decoration: underline;
  text-decoration-color: var(--pub-accent-wash);
  text-decoration-thickness: 3px;
  text-underline-offset: 3px;
}

.pub-title:focus-visible {
  outline: 2px solid var(--pub-accent);
  outline-offset: 3px;
  border-radius: 2px;
}

.pub-authors {
  font-family: "IBM Plex Sans", sans-serif;
  font-size: 0.9rem;
  color: var(--pub-ink);
  margin: 0 0 0.15rem;
}

.pub-authors strong { font-weight: 600; }

.pub-venue {
  font-family: "IBM Plex Sans", sans-serif;
  font-size: 0.85rem;
  font-style: italic;
  color: var(--pub-muted);
  margin: 0;
}

.pub-empty {
  max-width: 50rem;
  margin: 2rem auto 0;
  font-family: "IBM Plex Sans", sans-serif;
  color: var(--pub-muted);
}

@media (max-width: 640px) {
  .pub-year-group {
    grid-template-columns: 1fr;
    gap: 0.5rem;
  }
  .pub-year-rail {
    position: static;
  }
}

@media (prefers-reduced-motion: reduce) {
  .pub-page * { transition: none !important; }
}
</style>

<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,500;8..60,600&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@500&display=swap" rel="stylesheet">

<script>
(function () {
  var input = document.getElementById('pub-filter');
  var groups = document.querySelectorAll('.pub-year-group');
  var countEl = document.getElementById('pub-count');
  var emptyEl = document.getElementById('pub-empty');
  var emptyTerm = document.getElementById('pub-empty-term');
  var totalEntries = document.querySelectorAll('.pub-entry').length;

  function updateCount(visible) {
    countEl.textContent = visible === totalEntries
      ? totalEntries + ' papers'
      : visible + ' of ' + totalEntries;
  }

  updateCount(totalEntries);

  input.addEventListener('input', function () {
    var term = input.value.trim().toLowerCase();
    var visible = 0;

    groups.forEach(function (group) {
      var groupHasMatch = false;
      group.querySelectorAll('.pub-entry').forEach(function (entry) {
        var match = entry.getAttribute('data-search').indexOf(term) !== -1;
        entry.hidden = !match;
        if (match) { groupHasMatch = true; visible++; }
      });
      group.hidden = !groupHasMatch;
    });

    updateCount(visible);
    emptyEl.hidden = visible !== 0;
    if (visible === 0) emptyTerm.textContent = input.value.trim();
  });
})();
</script>