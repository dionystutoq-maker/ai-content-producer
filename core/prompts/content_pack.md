Task: turn one raw idea into a complete, publishable content pack.

Input:
- Raw idea / transcript: {{ idea }}
- Platform: {{ platform }}
- Goal: {{ goal }}
- Audience: {{ audience }}
- Preferred CTA: {{ cta_type }}
- Content language: {{ content_language_name }}

Brand voice:
{% if has_voice %}
{{ style_card }}
{% else %}
No brand voice profile was provided. Use a clear, human, conversational style without generic AI phrasing.
{% endif %}

Requirements:
- angle: one sentence with a clear promise and a specific audience.
- hooks: exactly 3, each at most 15 words, ready to say in the first 3 seconds. Use three different mechanics (for example: personal mistake, contrarian claim, concrete promise with a number).
- reels: 30-45 seconds, 6-8 scenes. Every scene has a timecode, a concrete visual, exact voiceover text and short on-screen text. The last scene contains the CTA.
- post.instagram: 700-1200 characters, strong first line, short paragraphs with line breaks, practical value, CTA matching the preferred type.
- post.telegram: 400-700 characters, scannable, no Instagram-only wording.
- hashtags: 5-10 relevant hashtags without duplicates.
- carousel: 6-7 slides. Slide 1 is a cover with a promise, the next slides deliver value, the last one is a CTA. Each slide has a title, concise text and a visual hint.
- Everything must be publishable as-is. No placeholders like "[insert]", "[your niche]" or "TODO".
