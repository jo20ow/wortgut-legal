---
layout: default
title: "Wortunterschiede: 50 Paare, die man leicht verwechselt"
description: "Anscheinend oder scheinbar? Effizient oder effektiv? 50 ähnliche Wörter, kurz erklärt, mit Beispiel, Merkhilfe und kleiner Übung."
permalink: /unterschied/
---
# Welches Wort trifft es?

Ähnliche Wörter, verschiedene Bedeutung. Jede Seite gibt dir die kurze Antwort, je ein Beispiel, eine Merkhilfe und eine kleine Übung.

{% assign gruppen = "Klassische Verwechslungen|Denken und urteilen|Gefühl und Haltung|Studium und Forschung|Ton und Stil|Beruf und Macht" | split: "|" %}
{% for g in gruppen %}
<h2>{{ g }}</h2>
<ul class="liste">
{% assign seiten = site.unterschied | where: "gruppe", g | sort: "h1" %}{% for s in seiten %}<li><a href="{{ s.url }}">{{ s.h1 }}</a><span>{{ s.teaser }}</span></li>
{% endfor %}</ul>
{% endfor %}

{% include app.html %}
