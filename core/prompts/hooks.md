Task: generate 3 fresh hooks for the same idea. They must differ from the previous hooks and use different mechanics.

Input:
- Idea: {{ idea }}
- Platform: {{ platform }}
- Audience: {{ audience }}
- Content language: {{ content_language_name }}
- Previous hooks:
{% for hook in previous_hooks %}
  {{ loop.index }}. {{ hook }}
{% endfor %}

Brand voice:
{% if has_voice %}
{{ style_card }}
{% else %}
No brand voice profile was provided. Use a clear, human, conversational style.
{% endif %}

Requirements:
- exactly 3 hooks, each at most 15 words;
- each hook must be speakable in the first 3 seconds;
- three distinct mechanics, not three versions of the same sentence;
- no clickbait that the video cannot deliver.
