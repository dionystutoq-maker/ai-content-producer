"""Pydantic schemas for every AI response and user request."""

from __future__ import annotations

from pydantic import BaseModel, Field

# ---------------------------------------------------------------------------
# Brand voice
# ---------------------------------------------------------------------------


class BrandVoice(BaseModel):
    tone_keywords: list[str] = Field(
        description="3-6 short adjectives describing the voice, in the requested language."
    )
    tone_description: str = Field(description="One paragraph describing the personality and energy.")
    syntax: str = Field(description="Sentence length, rhythm, punctuation and paragraph habits.")
    lexicon: list[str] = Field(description="Characteristic words, phrases and professional terms.")
    avoid: list[str] = Field(description="Words, clichés and tones this author avoids.")
    humor: str = Field(description="Level and type of humor or irony.")
    emoji_policy: str = Field(description="How often and which emojis are used.")
    hook_patterns: list[str] = Field(description="Typical ways this author opens a post or video.")
    cta_style: str = Field(description="How this author asks the audience to act.")
    structure: str = Field(description="How arguments and stories are usually structured.")
    exemplars: list[str] = Field(
        min_length=1,
        max_length=3,
        description="1-3 short verbatim fragments that best represent the voice.",
    )
    style_card: str = Field(
        description=(
            "Compact ready-to-use style instructions for another copywriter, "
            "at most 1000 characters. Must be actionable, not descriptive fluff."
        )
    )


# ---------------------------------------------------------------------------
# Content factory
# ---------------------------------------------------------------------------


class ContentRequest(BaseModel):
    idea: str = Field(description="Raw idea, topic or voice-message transcript.")
    platform: str = Field(description="Target platform key.")
    goal: str = Field(description="Business goal key.")
    audience: str = Field(default="", description="Target audience description.")
    cta_type: str = Field(description="Preferred call-to-action key.")
    content_language: str = Field(default="ru", description="ru or en.")
    use_brand_voice: bool = True


class Hook(BaseModel):
    text: str = Field(description="The hook itself, ready to say on camera, max 15 words.")
    mechanic: str = Field(description="Psychological or structural mechanic behind it.")
    why_it_works: str = Field(description="One sentence explaining why it stops the scroll.")


class ReelScene(BaseModel):
    time: str = Field(description="Timecode, for example '0-3 sec'.")
    visual: str = Field(description="What the viewer sees: framing, b-roll, text on screen.")
    voiceover: str = Field(description="Exact voiceover text.")
    on_screen_text: str = Field(description="Short text overlay.")


class ReelsScript(BaseModel):
    title: str
    duration_sec: int = Field(description="Total duration in seconds, 20-60.")
    music_mood: str
    scenes: list[ReelScene] = Field(min_length=4)
    cta: str


class PostCopy(BaseModel):
    instagram: str = Field(description="Full Instagram caption with line breaks.")
    telegram: str = Field(description="Full Telegram version, shorter and scannable.")
    hashtags: list[str] = Field(description="5-10 relevant hashtags without duplicates.")


class CarouselSlide(BaseModel):
    number: int
    title: str
    text: str
    visual: str = Field(description="Visual hint for this slide.")


class Carousel(BaseModel):
    title: str
    slides: list[CarouselSlide] = Field(min_length=5, max_length=7)


class ContentPack(BaseModel):
    angle: str = Field(description="The content angle in one sentence.")
    hooks: list[Hook] = Field(min_length=3, max_length=3)
    reels: ReelsScript
    post: PostCopy
    carousel: Carousel


class HooksOnly(BaseModel):
    hooks: list[Hook] = Field(min_length=3, max_length=3)


# ---------------------------------------------------------------------------
# Post analysis
# ---------------------------------------------------------------------------


class Metrics(BaseModel):
    views: int = 0
    likes: int = 0
    comments: int = 0
    saves: int = 0
    shares: int = 0
    engagement_rate: float | None = None
    save_rate: float | None = None
    share_rate: float | None = None


class AnalysisRequest(BaseModel):
    post_text: str
    platform: str
    author_type: str = Field(default="mine", description="mine or competitor")
    content_language: str = Field(default="ru", description="ru or en.")
    metrics: Metrics


class Trigger(BaseModel):
    name: str = Field(description="Name of the psychological trigger.")
    evidence: str = Field(description="Short exact quote or concrete detail from the post.")
    strength: int = Field(ge=1, le=5, description="How strongly the trigger is used, 1-5.")


class AdaptationIdea(BaseModel):
    title: str
    hook: str = Field(description="Ready-to-use first line for the author's own post.")
    format: str = Field(description="Format: Reels, carousel, text post, story, etc.")
    why: str = Field(description="Why this mechanic translates to the author's niche.")


class PostAnalysis(BaseModel):
    verdict: str = Field(description="2-3 sentence verdict on why the post performed.")
    why_it_worked: list[str] = Field(min_length=3, description="Specific reasons grounded in the text.")
    triggers: list[Trigger] = Field(min_length=2)
    metrics_reading: str = Field(description="Interpretation of views, ER, saves and shares.")
    structure_breakdown: str = Field(description="Hook, retention, payoff, CTA breakdown.")
    adaptation_ideas: list[AdaptationIdea] = Field(min_length=3, max_length=3)
    avoid: list[str] = Field(description="What not to copy and which traps to avoid.")
