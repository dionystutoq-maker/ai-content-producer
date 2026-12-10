import streamlit as st

from core.i18n import get_lang, t
from core.schemas import BrandVoice
from core.services import brand_voice_service as service
from ui.components import demo_banner, download_json, page_header, tag_line


def _details(voice: BrandVoice) -> None:
    with st.expander(t("bv.result_title")):
        st.markdown(f"**{t('bv.field_tone')}**")
        tag_line(voice.tone_keywords)
        st.write(voice.tone_description)
        st.markdown(f"**{t('bv.field_syntax')}**")
        st.write(voice.syntax)
        st.markdown(f"**{t('bv.field_lexicon')}**")
        st.write(", ".join(voice.lexicon))
        st.markdown(f"**{t('bv.field_avoid')}**")
        st.write(", ".join(voice.avoid))
        st.markdown(f"**{t('bv.field_humor')}**")
        st.write(voice.humor)
        st.markdown(f"**{t('bv.field_emoji')}**")
        st.write(voice.emoji_policy)
        st.markdown(f"**{t('bv.field_hooks')}**")
        st.write(" · ".join(voice.hook_patterns))
        st.markdown(f"**{t('bv.field_cta')}**")
        st.write(voice.cta_style)
        st.markdown(f"**{t('bv.field_structure')}**")
        st.write(voice.structure)
        st.markdown(f"**{t('bv.field_exemplars')}**")
        for exemplar in voice.exemplars:
            st.markdown(f"> {exemplar}")


def _render_form(can_cancel: bool) -> None:
    if can_cancel and st.button(f"← {t('common.cancel')}"):
        st.session_state["bv_editing"] = False
        st.rerun()

    st.subheader(t("bv.samples_title"))
    st.caption(t("bv.tips"))
    with st.form("brand_voice_form"):
        samples = []
        for number in range(1, 6):
            samples.append(
                st.text_area(
                    t("bv.sample_label", n=number),
                    key=f"bv_sample_{number}",
                    height=140,
                    placeholder=t("bv.sample_placeholder"),
                )
            )
        submitted = st.form_submit_button(t("bv.extract"), type="primary")

    if not submitted:
        return

    filled = [sample.strip() for sample in samples if sample.strip()]
    if len(filled) < 3:
        st.error(t("bv.need_three", count=len(filled)))
        return
    short_numbers = [str(index + 1) for index, sample in enumerate(samples) if sample.strip() and len(sample.strip()) < 60]
    if short_numbers:
        st.error(t("bv.too_short", nums=", ".join(short_numbers)))
        return

    with st.spinner(t("bv.extracting")):
        try:
            voice = service.extract_brand_voice(filled, get_lang())
        except Exception as exc:  # noqa: BLE001 - friendly UI error
            from ui.components import handle_generation_error

            handle_generation_error(exc)
            return

    st.session_state["bv_draft"] = {
        "voice": voice.model_dump(),
        "samples_count": len(filled),
        "language": get_lang(),
    }
    st.session_state["bv_editing"] = True
    st.rerun()


def _render_draft(draft: dict) -> None:
    voice = BrandVoice.model_validate(draft["voice"])
    st.subheader(t("bv.result_title"))
    st.caption(t("bv.style_card_help"))
    _details(voice)
    edited = st.text_area(
        t("bv.style_card"),
        value=voice.style_card,
        height=260,
        key="bv_style_edit",
    )
    left, right = st.columns(2)
    if left.button(t("bv.save"), type="primary"):
        voice.style_card = edited.strip() or voice.style_card
        service.save_brand_voice(voice, int(draft["samples_count"]), str(draft["language"]))
        st.session_state.pop("bv_draft", None)
        st.session_state["bv_editing"] = False
        st.session_state["bv_flash"] = True
        st.rerun()
    download_json(
        t("bv.download_json"),
        {"voice": voice.model_dump(), "language": draft["language"]},
        "brand_voice.json",
        key="bv_download_draft",
    )


def _render_saved(voice: BrandVoice, meta: dict) -> None:
    st.subheader(t("bv.current_title"))
    source = f"{meta.get('provider', '—')} / {meta.get('model', '—')}"
    st.caption(
        f"{t('bv.updated')}: {str(meta.get('updated_at', '—')).replace('T', ' ')[:16]} · "
        f"{t('bv.samples_count')}: {meta.get('samples_count', '—')} · {t('bv.source')}: {source}"
    )
    st.code(voice.style_card, language=None)
    _details(voice)

    left, right, danger = st.columns(3)
    if left.button(t("bv.new_analysis")):
        st.session_state["bv_editing"] = True
        st.rerun()
    download_json(
        t("bv.download_json"),
        {"meta": meta, "voice": voice.model_dump()},
        "brand_voice.json",
        key="bv_download_saved",
    )
    if danger.button(t("bv.clear")):
        if st.session_state.get("bv_confirm_delete"):
            service.clear_brand_voice()
            st.session_state.pop("bv_confirm_delete", None)
            st.session_state["bv_editing"] = False
            st.toast(t("bv.cleared"))
            st.rerun()
        st.session_state["bv_confirm_delete"] = True
    if st.session_state.get("bv_confirm_delete"):
        st.warning(t("bv.clear_confirm"))


page_header(t("bv.title"), t("bv.subtitle"), "🗣️")
demo_banner()

if st.session_state.pop("bv_flash", False):
    st.success(t("bv.saved"))

loaded = service.load_brand_voice()
draft = st.session_state.get("bv_draft")
editing = st.session_state.get("bv_editing", False)

if draft:
    _render_draft(draft)
elif loaded and not editing:
    _render_saved(*loaded)
else:
    if not loaded:
        st.caption(t("bv.no_profile"))
    _render_form(can_cancel=bool(loaded))
