---
layout: about
title: about
permalink: /
subtitle: Building and evaluating AI for high-stakes decisions

profile:
  align: right
  image: profile_pic.png
  image_circular: true # crops the image to make it circular
  more_info:

selected_papers: true # includes a list of papers marked as "selected={true}"
social: true # includes social icons at the bottom of the page

announcements:
  enabled: true
  scrollable: true
  limit: 5

latest_posts:
  enabled: true
  scrollable: true
  limit: 3
---

I build AI systems for settings where a wrong answer has consequences, and I measure whether they are good enough to trust. I am a postdoctoral research scholar at the University of Illinois Chicago, where I work on clinical AI.

I build the system and its evaluation together. My latest is a multi-step, tool-using AI agent that drafts research impact records, turning a task estimated at 15 hours into a median of 14 minutes of review. I owned its evaluation end to end, from a precision-and-recall regression gate on every prompt change to live review, where two independent reviewers accepted or edited 81.7% of its findings.

My PhD was on evaluation, asking why results in language and speech research fail to reproduce. I audited 27,717 papers across seven conferences for how they report experiments, and ran four reproduction studies of human evaluations with the international ReproHum consortium. Rerunning published evaluations, I found 66% relative variability in human grammar ratings of the same system, the kind of instability that also affects the ratings used to train reward models and benchmark LLM judges.

Outside academia, I apply the same approach to public systems. [Chicago's Fire Inspection Gap](/blog/2026/chicagos-fire-inspection-gap/) starts from an audit finding that only 16.8% of the city's fire inspection records showed an annual inspection, then builds a public-data inventory, a risk-ranked inspection queue, and a costed plan to close the gap.
