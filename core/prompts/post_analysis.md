Task: reverse-engineer why this post performed the way it did.

Input:
- Post author: {{ author }}
- Platform: {{ platform }}
- Post text:
"""
{{ post_text }}
"""

Metrics (already calculated, do not recalculate):
- Views / reach: {{ views }}
- Likes: {{ likes }}
- Comments: {{ comments }}
- Saves: {{ saves }}
- Shares: {{ shares }}
- Engagement rate: {{ engagement_rate }}
- Save rate: {{ save_rate }}
- Share rate: {{ share_rate }}

Rules:
- Write in {{ language_name }}.
- Be specific and grounded in the post text.
- evidence for every trigger: a short exact quote from the post (max 12 words) or a concrete detail. If there is no quote, say what detail you mean.
- triggers: 2-5 items, strength 1-5.
- why_it_worked: 3-5 reasons, each tied to a specific line or metric.
- metrics_reading: explain what the numbers say about the audience reaction. Do not invent benchmarks; compare the metrics to each other.
- structure_breakdown: hook → retention → payoff → CTA.
- adaptation_ideas: exactly 3 ideas for the author's own blog. Each has a ready-to-use first line in the author's potential voice, a format and a reason.
- avoid: what not to copy and which traps to avoid.
- No generic advice like "be authentic" or "provide value".
