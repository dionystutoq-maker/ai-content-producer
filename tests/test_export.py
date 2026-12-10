from core.demo_fixtures import demo_analysis, demo_brand_voice, demo_content_pack
from core.export import analysis_md, brand_voice_md, content_pack_md
from core.schemas import AnalysisRequest, BrandVoice, ContentPack, PostAnalysis
from core.utils.metrics import compute_metrics
from tests.test_demo import SAMPLES, make_request


def test_brand_voice_markdown():
    voice = BrandVoice.model_validate(demo_brand_voice(SAMPLES, "ru"))
    text = brand_voice_md(voice, {"updated_at": "2026-01-01", "samples_count": 3}, "ru")
    assert "# Профиль бренда" in text
    assert voice.style_card in text


def test_content_pack_markdown():
    request = make_request("ru")
    pack = ContentPack.model_validate(demo_content_pack(request))
    text = content_pack_md(pack, request, "ru")
    assert "# Контент-пак" in text
    assert "## Сценарий Reels" in text
    assert "## Карусель" in text


def test_analysis_markdown():
    request = AnalysisRequest(
        post_text="Тестовый пост с конкретной мыслью и понятным выводом для читателя.",
        platform="instagram",
        author_type="mine",
        content_language="ru",
        metrics=compute_metrics(1000, 50, 10, 20, 5),
    )
    analysis = PostAnalysis.model_validate(demo_analysis(request))
    text = analysis_md(analysis, request, "ru")
    assert "# Разбор поста" in text
    assert "## Вердикт" in text
