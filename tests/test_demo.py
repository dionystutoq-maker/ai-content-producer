import pytest

from core.demo_fixtures import (
    demo_analysis,
    demo_brand_voice,
    demo_content_pack,
    demo_hooks,
)
from core.schemas import (
    AnalysisRequest,
    BrandVoice,
    ContentPack,
    ContentRequest,
    HooksOnly,
    PostAnalysis,
)
from core.utils.metrics import compute_metrics

SAMPLES = [
    "Сегодня разобрал, почему большинство советов по контенту не работают. "
    "Проблема не в инструментах, а в последовательности. Сначала цель, потом процесс. "
    "Сохрани этот пост и попробуй один шаг сегодня.",
    "Я перестал гнаться за охватами и начал писать для ста человек. "
    "Оказалось, что глубина важнее ширины. Люди отвечают, когда чувствуют конкретику.",
    "Три вещи, которые я делаю каждую неделю: разбираю один успешный пост, "
    "пишу черновик без редактуры и показываю его пяти людям. Это скучно, но работает.",
]


def make_request(language: str) -> ContentRequest:
    return ContentRequest(
        idea="Почему экспертам стоит писать для узкой аудитории",
        platform="instagram",
        goal="saves",
        audience="начинающие эксперты",
        cta_type="soft",
        content_language=language,
        use_brand_voice=True,
    )


@pytest.mark.parametrize("language", ["ru", "en"])
def test_demo_brand_voice_is_valid(language):
    voice = BrandVoice.model_validate(demo_brand_voice(SAMPLES, language))
    assert voice.tone_keywords
    assert voice.style_card
    assert 1 <= len(voice.exemplars) <= 3


@pytest.mark.parametrize("language", ["ru", "en"])
def test_demo_content_pack_is_valid(language):
    pack = ContentPack.model_validate(demo_content_pack(make_request(language)))
    assert len(pack.hooks) == 3
    assert 5 <= len(pack.carousel.slides) <= 7
    assert len(pack.reels.scenes) >= 4
    assert pack.post.instagram
    assert pack.post.telegram


def test_demo_hooks_differ_from_pack():
    request = make_request("ru")
    pack = demo_content_pack(request)
    fresh = HooksOnly.model_validate(demo_hooks(request))
    pack_texts = {hook["text"] for hook in pack["hooks"]}
    assert all(hook.text not in pack_texts for hook in fresh.hooks)


@pytest.mark.parametrize("language", ["ru", "en"])
def test_demo_analysis_is_valid(language):
    request = AnalysisRequest(
        post_text=(
            "Почему я перестал гнаться за охватами. Три года я смотрел на цифры, "
            "которые ничего не значили. Потом оставил одну метрику и начал писать "
            "для ста человек. Сохрани этот пост, если узнал себя."
        ),
        platform="instagram",
        author_type="competitor",
        content_language=language,
        metrics=compute_metrics(12000, 540, 87, 310, 65),
    )
    analysis = PostAnalysis.model_validate(demo_analysis(request))
    assert analysis.verdict
    assert len(analysis.why_it_worked) >= 3
    assert len(analysis.triggers) >= 2
    assert len(analysis.adaptation_ideas) == 3


def test_demo_analysis_handles_zero_views():
    request = AnalysisRequest(
        post_text="Короткий пост без метрик, но с конкретной мыслью и понятным выводом для читателя.",
        platform="telegram",
        author_type="mine",
        content_language="ru",
        metrics=compute_metrics(0, 0, 0, 0, 0),
    )
    analysis = PostAnalysis.model_validate(demo_analysis(request))
    assert analysis.metrics_reading
