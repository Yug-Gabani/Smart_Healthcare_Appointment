"""
Provider-agnostic LLM factory for PulseCare ai-service.

Selection order (first match wins):
  1. GOOGLE_API_KEY set  -> Google AI Studio / Gemini (free tier)
  2. OPENROUTER_API_KEY set -> OpenRouter (any model that proxy supports)
  3. Neither             -> None, caller falls back to deterministic rules

Why both? Google AI Studio has a generous free tier (no credit top-up
needed for a student demo); OpenRouter is kept as a drop-in alternative
when users already have that account or want Claude. The Spring Boot
backend doesn't care which runs — it only sees the ai-service HTTP API.
"""

from __future__ import annotations

import os
from typing import Optional


# Default models. Override via GOOGLE_MODEL / OPENROUTER_MODEL in .env.
# gemini-2.5-flash-lite is the current cheap/fast Google model; haiku-4.5
# is the current cheap/fast Anthropic model on OpenRouter.
_DEFAULT_GOOGLE_MODEL = "gemini-2.5-flash-lite"
_DEFAULT_OPENROUTER_MODEL = "anthropic/claude-haiku-4.5"
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_extract_text__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_extract_text__mutmut)
def extract_text(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_orig(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_1(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = None
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_2(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if (resp is not None) and False else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_3(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if (resp is not None) or True else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_4(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(None, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_5(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, None, "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_6(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", None) if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_7(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr("content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_8(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_9(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", ) if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_10(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "XXcontentXX", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_11(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "CONTENT", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_12(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "XXXX") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_13(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_14(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else "XXXX"
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_15(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is not None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_16(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return "XXXX"
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_17(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = None
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_18(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(None)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_19(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = None
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_20(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") and ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_21(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") and block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_22(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get(None) or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_23(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("XXtextXX") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_24(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("TEXT") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_25(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get(None) or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_26(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("XXcontentXX") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_27(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("CONTENT") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_28(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or "XXXX"
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_29(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) or text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_30(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(None)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_31(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = None
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_32(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(None, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_33(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, None, None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_34(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr("text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_35(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_36(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", )
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_37(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "XXtextXX", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_38(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "TEXT", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_39(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) or text:
                    parts.append(text)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_40(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(None)
        return "".join(parts)
    return str(content)


def x_extract_text__mutmut_41(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(None)
    return str(content)


def x_extract_text__mutmut_42(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "XXXX".join(parts)
    return str(content)


def x_extract_text__mutmut_43(resp) -> str:
    """
    Normalize an LLM response's `content` to a plain string.

    langchain-openai returns `content` as a str.
    langchain-google-genai 4.x returns it as a list of content blocks like
      [{"type": "text", "text": "..."}]
    so a naive `.strip()` on it blows up. This helper handles both.
    """
    content = getattr(resp, "content", "") if resp is not None else ""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text") or block.get("content") or ""
                if isinstance(text, str) and text:
                    parts.append(text)
            else:
                # Pydantic / dataclass-style blocks with a .text attribute.
                text = getattr(block, "text", None)
                if isinstance(text, str) and text:
                    parts.append(text)
        return "".join(parts)
    return str(None)

mutants_x_extract_text__mutmut['_mutmut_orig'] = x_extract_text__mutmut_orig # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_1'] = x_extract_text__mutmut_1 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_2'] = x_extract_text__mutmut_2 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_3'] = x_extract_text__mutmut_3 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_4'] = x_extract_text__mutmut_4 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_5'] = x_extract_text__mutmut_5 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_6'] = x_extract_text__mutmut_6 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_7'] = x_extract_text__mutmut_7 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_8'] = x_extract_text__mutmut_8 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_9'] = x_extract_text__mutmut_9 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_10'] = x_extract_text__mutmut_10 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_11'] = x_extract_text__mutmut_11 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_12'] = x_extract_text__mutmut_12 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_13'] = x_extract_text__mutmut_13 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_14'] = x_extract_text__mutmut_14 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_15'] = x_extract_text__mutmut_15 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_16'] = x_extract_text__mutmut_16 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_17'] = x_extract_text__mutmut_17 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_18'] = x_extract_text__mutmut_18 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_19'] = x_extract_text__mutmut_19 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_20'] = x_extract_text__mutmut_20 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_21'] = x_extract_text__mutmut_21 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_22'] = x_extract_text__mutmut_22 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_23'] = x_extract_text__mutmut_23 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_24'] = x_extract_text__mutmut_24 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_25'] = x_extract_text__mutmut_25 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_26'] = x_extract_text__mutmut_26 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_27'] = x_extract_text__mutmut_27 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_28'] = x_extract_text__mutmut_28 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_29'] = x_extract_text__mutmut_29 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_30'] = x_extract_text__mutmut_30 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_31'] = x_extract_text__mutmut_31 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_32'] = x_extract_text__mutmut_32 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_33'] = x_extract_text__mutmut_33 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_34'] = x_extract_text__mutmut_34 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_35'] = x_extract_text__mutmut_35 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_36'] = x_extract_text__mutmut_36 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_37'] = x_extract_text__mutmut_37 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_38'] = x_extract_text__mutmut_38 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_39'] = x_extract_text__mutmut_39 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_40'] = x_extract_text__mutmut_40 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_41'] = x_extract_text__mutmut_41 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_42'] = x_extract_text__mutmut_42 # type: ignore # mutmut generated
mutants_x_extract_text__mutmut['x_extract_text__mutmut_43'] = x_extract_text__mutmut_43 # type: ignore # mutmut generated
mutants_x_active_provider__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_active_provider__mutmut)
def active_provider() -> str:
    """Return 'google', 'openrouter', or 'none' — useful for /health."""
    if os.getenv("GOOGLE_API_KEY", "").strip():
        return "google"
    if os.getenv("OPENROUTER_API_KEY", "").strip():
        return "openrouter"
    return "none"


def x_active_provider__mutmut_orig() -> str:
    """Return 'google', 'openrouter', or 'none' — useful for /health."""
    if os.getenv("GOOGLE_API_KEY", "").strip():
        return "google"
    if os.getenv("OPENROUTER_API_KEY", "").strip():
        return "openrouter"
    return "none"


def x_active_provider__mutmut_1() -> str:
    """Return 'google', 'openrouter', or 'none' — useful for /health."""
    if os.getenv(None, "").strip():
        return "google"
    if os.getenv("OPENROUTER_API_KEY", "").strip():
        return "openrouter"
    return "none"


def x_active_provider__mutmut_2() -> str:
    """Return 'google', 'openrouter', or 'none' — useful for /health."""
    if os.getenv("GOOGLE_API_KEY", None).strip():
        return "google"
    if os.getenv("OPENROUTER_API_KEY", "").strip():
        return "openrouter"
    return "none"


def x_active_provider__mutmut_3() -> str:
    """Return 'google', 'openrouter', or 'none' — useful for /health."""
    if os.getenv("").strip():
        return "google"
    if os.getenv("OPENROUTER_API_KEY", "").strip():
        return "openrouter"
    return "none"


def x_active_provider__mutmut_4() -> str:
    """Return 'google', 'openrouter', or 'none' — useful for /health."""
    if os.getenv("GOOGLE_API_KEY", ).strip():
        return "google"
    if os.getenv("OPENROUTER_API_KEY", "").strip():
        return "openrouter"
    return "none"


def x_active_provider__mutmut_5() -> str:
    """Return 'google', 'openrouter', or 'none' — useful for /health."""
    if os.getenv("XXGOOGLE_API_KEYXX", "").strip():
        return "google"
    if os.getenv("OPENROUTER_API_KEY", "").strip():
        return "openrouter"
    return "none"


def x_active_provider__mutmut_6() -> str:
    """Return 'google', 'openrouter', or 'none' — useful for /health."""
    if os.getenv("google_api_key", "").strip():
        return "google"
    if os.getenv("OPENROUTER_API_KEY", "").strip():
        return "openrouter"
    return "none"


def x_active_provider__mutmut_7() -> str:
    """Return 'google', 'openrouter', or 'none' — useful for /health."""
    if os.getenv("GOOGLE_API_KEY", "XXXX").strip():
        return "google"
    if os.getenv("OPENROUTER_API_KEY", "").strip():
        return "openrouter"
    return "none"


def x_active_provider__mutmut_8() -> str:
    """Return 'google', 'openrouter', or 'none' — useful for /health."""
    if os.getenv("GOOGLE_API_KEY", "").strip():
        return "XXgoogleXX"
    if os.getenv("OPENROUTER_API_KEY", "").strip():
        return "openrouter"
    return "none"


def x_active_provider__mutmut_9() -> str:
    """Return 'google', 'openrouter', or 'none' — useful for /health."""
    if os.getenv("GOOGLE_API_KEY", "").strip():
        return "GOOGLE"
    if os.getenv("OPENROUTER_API_KEY", "").strip():
        return "openrouter"
    return "none"


def x_active_provider__mutmut_10() -> str:
    """Return 'google', 'openrouter', or 'none' — useful for /health."""
    if os.getenv("GOOGLE_API_KEY", "").strip():
        return "google"
    if os.getenv(None, "").strip():
        return "openrouter"
    return "none"


def x_active_provider__mutmut_11() -> str:
    """Return 'google', 'openrouter', or 'none' — useful for /health."""
    if os.getenv("GOOGLE_API_KEY", "").strip():
        return "google"
    if os.getenv("OPENROUTER_API_KEY", None).strip():
        return "openrouter"
    return "none"


def x_active_provider__mutmut_12() -> str:
    """Return 'google', 'openrouter', or 'none' — useful for /health."""
    if os.getenv("GOOGLE_API_KEY", "").strip():
        return "google"
    if os.getenv("").strip():
        return "openrouter"
    return "none"


def x_active_provider__mutmut_13() -> str:
    """Return 'google', 'openrouter', or 'none' — useful for /health."""
    if os.getenv("GOOGLE_API_KEY", "").strip():
        return "google"
    if os.getenv("OPENROUTER_API_KEY", ).strip():
        return "openrouter"
    return "none"


def x_active_provider__mutmut_14() -> str:
    """Return 'google', 'openrouter', or 'none' — useful for /health."""
    if os.getenv("GOOGLE_API_KEY", "").strip():
        return "google"
    if os.getenv("XXOPENROUTER_API_KEYXX", "").strip():
        return "openrouter"
    return "none"


def x_active_provider__mutmut_15() -> str:
    """Return 'google', 'openrouter', or 'none' — useful for /health."""
    if os.getenv("GOOGLE_API_KEY", "").strip():
        return "google"
    if os.getenv("openrouter_api_key", "").strip():
        return "openrouter"
    return "none"


def x_active_provider__mutmut_16() -> str:
    """Return 'google', 'openrouter', or 'none' — useful for /health."""
    if os.getenv("GOOGLE_API_KEY", "").strip():
        return "google"
    if os.getenv("OPENROUTER_API_KEY", "XXXX").strip():
        return "openrouter"
    return "none"


def x_active_provider__mutmut_17() -> str:
    """Return 'google', 'openrouter', or 'none' — useful for /health."""
    if os.getenv("GOOGLE_API_KEY", "").strip():
        return "google"
    if os.getenv("OPENROUTER_API_KEY", "").strip():
        return "XXopenrouterXX"
    return "none"


def x_active_provider__mutmut_18() -> str:
    """Return 'google', 'openrouter', or 'none' — useful for /health."""
    if os.getenv("GOOGLE_API_KEY", "").strip():
        return "google"
    if os.getenv("OPENROUTER_API_KEY", "").strip():
        return "OPENROUTER"
    return "none"


def x_active_provider__mutmut_19() -> str:
    """Return 'google', 'openrouter', or 'none' — useful for /health."""
    if os.getenv("GOOGLE_API_KEY", "").strip():
        return "google"
    if os.getenv("OPENROUTER_API_KEY", "").strip():
        return "openrouter"
    return "XXnoneXX"


def x_active_provider__mutmut_20() -> str:
    """Return 'google', 'openrouter', or 'none' — useful for /health."""
    if os.getenv("GOOGLE_API_KEY", "").strip():
        return "google"
    if os.getenv("OPENROUTER_API_KEY", "").strip():
        return "openrouter"
    return "NONE"

mutants_x_active_provider__mutmut['_mutmut_orig'] = x_active_provider__mutmut_orig # type: ignore # mutmut generated
mutants_x_active_provider__mutmut['x_active_provider__mutmut_1'] = x_active_provider__mutmut_1 # type: ignore # mutmut generated
mutants_x_active_provider__mutmut['x_active_provider__mutmut_2'] = x_active_provider__mutmut_2 # type: ignore # mutmut generated
mutants_x_active_provider__mutmut['x_active_provider__mutmut_3'] = x_active_provider__mutmut_3 # type: ignore # mutmut generated
mutants_x_active_provider__mutmut['x_active_provider__mutmut_4'] = x_active_provider__mutmut_4 # type: ignore # mutmut generated
mutants_x_active_provider__mutmut['x_active_provider__mutmut_5'] = x_active_provider__mutmut_5 # type: ignore # mutmut generated
mutants_x_active_provider__mutmut['x_active_provider__mutmut_6'] = x_active_provider__mutmut_6 # type: ignore # mutmut generated
mutants_x_active_provider__mutmut['x_active_provider__mutmut_7'] = x_active_provider__mutmut_7 # type: ignore # mutmut generated
mutants_x_active_provider__mutmut['x_active_provider__mutmut_8'] = x_active_provider__mutmut_8 # type: ignore # mutmut generated
mutants_x_active_provider__mutmut['x_active_provider__mutmut_9'] = x_active_provider__mutmut_9 # type: ignore # mutmut generated
mutants_x_active_provider__mutmut['x_active_provider__mutmut_10'] = x_active_provider__mutmut_10 # type: ignore # mutmut generated
mutants_x_active_provider__mutmut['x_active_provider__mutmut_11'] = x_active_provider__mutmut_11 # type: ignore # mutmut generated
mutants_x_active_provider__mutmut['x_active_provider__mutmut_12'] = x_active_provider__mutmut_12 # type: ignore # mutmut generated
mutants_x_active_provider__mutmut['x_active_provider__mutmut_13'] = x_active_provider__mutmut_13 # type: ignore # mutmut generated
mutants_x_active_provider__mutmut['x_active_provider__mutmut_14'] = x_active_provider__mutmut_14 # type: ignore # mutmut generated
mutants_x_active_provider__mutmut['x_active_provider__mutmut_15'] = x_active_provider__mutmut_15 # type: ignore # mutmut generated
mutants_x_active_provider__mutmut['x_active_provider__mutmut_16'] = x_active_provider__mutmut_16 # type: ignore # mutmut generated
mutants_x_active_provider__mutmut['x_active_provider__mutmut_17'] = x_active_provider__mutmut_17 # type: ignore # mutmut generated
mutants_x_active_provider__mutmut['x_active_provider__mutmut_18'] = x_active_provider__mutmut_18 # type: ignore # mutmut generated
mutants_x_active_provider__mutmut['x_active_provider__mutmut_19'] = x_active_provider__mutmut_19 # type: ignore # mutmut generated
mutants_x_active_provider__mutmut['x_active_provider__mutmut_20'] = x_active_provider__mutmut_20 # type: ignore # mutmut generated
mutants_x_active_model__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_active_model__mutmut)
def active_model() -> str:
    """Return the model id currently in use (for /health reporting)."""
    provider = active_provider()
    if provider == "google":
        return os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL)
    if provider == "openrouter":
        return os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL)
    return ""


def x_active_model__mutmut_orig() -> str:
    """Return the model id currently in use (for /health reporting)."""
    provider = active_provider()
    if provider == "google":
        return os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL)
    if provider == "openrouter":
        return os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL)
    return ""


def x_active_model__mutmut_1() -> str:
    """Return the model id currently in use (for /health reporting)."""
    provider = None
    if provider == "google":
        return os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL)
    if provider == "openrouter":
        return os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL)
    return ""


def x_active_model__mutmut_2() -> str:
    """Return the model id currently in use (for /health reporting)."""
    provider = active_provider()
    if provider != "google":
        return os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL)
    if provider == "openrouter":
        return os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL)
    return ""


def x_active_model__mutmut_3() -> str:
    """Return the model id currently in use (for /health reporting)."""
    provider = active_provider()
    if provider == "XXgoogleXX":
        return os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL)
    if provider == "openrouter":
        return os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL)
    return ""


def x_active_model__mutmut_4() -> str:
    """Return the model id currently in use (for /health reporting)."""
    provider = active_provider()
    if provider == "GOOGLE":
        return os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL)
    if provider == "openrouter":
        return os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL)
    return ""


def x_active_model__mutmut_5() -> str:
    """Return the model id currently in use (for /health reporting)."""
    provider = active_provider()
    if provider == "google":
        return os.getenv(None, _DEFAULT_GOOGLE_MODEL)
    if provider == "openrouter":
        return os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL)
    return ""


def x_active_model__mutmut_6() -> str:
    """Return the model id currently in use (for /health reporting)."""
    provider = active_provider()
    if provider == "google":
        return os.getenv("GOOGLE_MODEL", None)
    if provider == "openrouter":
        return os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL)
    return ""


def x_active_model__mutmut_7() -> str:
    """Return the model id currently in use (for /health reporting)."""
    provider = active_provider()
    if provider == "google":
        return os.getenv(_DEFAULT_GOOGLE_MODEL)
    if provider == "openrouter":
        return os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL)
    return ""


def x_active_model__mutmut_8() -> str:
    """Return the model id currently in use (for /health reporting)."""
    provider = active_provider()
    if provider == "google":
        return os.getenv("GOOGLE_MODEL", )
    if provider == "openrouter":
        return os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL)
    return ""


def x_active_model__mutmut_9() -> str:
    """Return the model id currently in use (for /health reporting)."""
    provider = active_provider()
    if provider == "google":
        return os.getenv("XXGOOGLE_MODELXX", _DEFAULT_GOOGLE_MODEL)
    if provider == "openrouter":
        return os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL)
    return ""


def x_active_model__mutmut_10() -> str:
    """Return the model id currently in use (for /health reporting)."""
    provider = active_provider()
    if provider == "google":
        return os.getenv("google_model", _DEFAULT_GOOGLE_MODEL)
    if provider == "openrouter":
        return os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL)
    return ""


def x_active_model__mutmut_11() -> str:
    """Return the model id currently in use (for /health reporting)."""
    provider = active_provider()
    if provider == "google":
        return os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL)
    if provider != "openrouter":
        return os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL)
    return ""


def x_active_model__mutmut_12() -> str:
    """Return the model id currently in use (for /health reporting)."""
    provider = active_provider()
    if provider == "google":
        return os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL)
    if provider == "XXopenrouterXX":
        return os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL)
    return ""


def x_active_model__mutmut_13() -> str:
    """Return the model id currently in use (for /health reporting)."""
    provider = active_provider()
    if provider == "google":
        return os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL)
    if provider == "OPENROUTER":
        return os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL)
    return ""


def x_active_model__mutmut_14() -> str:
    """Return the model id currently in use (for /health reporting)."""
    provider = active_provider()
    if provider == "google":
        return os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL)
    if provider == "openrouter":
        return os.getenv(None, _DEFAULT_OPENROUTER_MODEL)
    return ""


def x_active_model__mutmut_15() -> str:
    """Return the model id currently in use (for /health reporting)."""
    provider = active_provider()
    if provider == "google":
        return os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL)
    if provider == "openrouter":
        return os.getenv("OPENROUTER_MODEL", None)
    return ""


def x_active_model__mutmut_16() -> str:
    """Return the model id currently in use (for /health reporting)."""
    provider = active_provider()
    if provider == "google":
        return os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL)
    if provider == "openrouter":
        return os.getenv(_DEFAULT_OPENROUTER_MODEL)
    return ""


def x_active_model__mutmut_17() -> str:
    """Return the model id currently in use (for /health reporting)."""
    provider = active_provider()
    if provider == "google":
        return os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL)
    if provider == "openrouter":
        return os.getenv("OPENROUTER_MODEL", )
    return ""


def x_active_model__mutmut_18() -> str:
    """Return the model id currently in use (for /health reporting)."""
    provider = active_provider()
    if provider == "google":
        return os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL)
    if provider == "openrouter":
        return os.getenv("XXOPENROUTER_MODELXX", _DEFAULT_OPENROUTER_MODEL)
    return ""


def x_active_model__mutmut_19() -> str:
    """Return the model id currently in use (for /health reporting)."""
    provider = active_provider()
    if provider == "google":
        return os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL)
    if provider == "openrouter":
        return os.getenv("openrouter_model", _DEFAULT_OPENROUTER_MODEL)
    return ""


def x_active_model__mutmut_20() -> str:
    """Return the model id currently in use (for /health reporting)."""
    provider = active_provider()
    if provider == "google":
        return os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL)
    if provider == "openrouter":
        return os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL)
    return "XXXX"

mutants_x_active_model__mutmut['_mutmut_orig'] = x_active_model__mutmut_orig # type: ignore # mutmut generated
mutants_x_active_model__mutmut['x_active_model__mutmut_1'] = x_active_model__mutmut_1 # type: ignore # mutmut generated
mutants_x_active_model__mutmut['x_active_model__mutmut_2'] = x_active_model__mutmut_2 # type: ignore # mutmut generated
mutants_x_active_model__mutmut['x_active_model__mutmut_3'] = x_active_model__mutmut_3 # type: ignore # mutmut generated
mutants_x_active_model__mutmut['x_active_model__mutmut_4'] = x_active_model__mutmut_4 # type: ignore # mutmut generated
mutants_x_active_model__mutmut['x_active_model__mutmut_5'] = x_active_model__mutmut_5 # type: ignore # mutmut generated
mutants_x_active_model__mutmut['x_active_model__mutmut_6'] = x_active_model__mutmut_6 # type: ignore # mutmut generated
mutants_x_active_model__mutmut['x_active_model__mutmut_7'] = x_active_model__mutmut_7 # type: ignore # mutmut generated
mutants_x_active_model__mutmut['x_active_model__mutmut_8'] = x_active_model__mutmut_8 # type: ignore # mutmut generated
mutants_x_active_model__mutmut['x_active_model__mutmut_9'] = x_active_model__mutmut_9 # type: ignore # mutmut generated
mutants_x_active_model__mutmut['x_active_model__mutmut_10'] = x_active_model__mutmut_10 # type: ignore # mutmut generated
mutants_x_active_model__mutmut['x_active_model__mutmut_11'] = x_active_model__mutmut_11 # type: ignore # mutmut generated
mutants_x_active_model__mutmut['x_active_model__mutmut_12'] = x_active_model__mutmut_12 # type: ignore # mutmut generated
mutants_x_active_model__mutmut['x_active_model__mutmut_13'] = x_active_model__mutmut_13 # type: ignore # mutmut generated
mutants_x_active_model__mutmut['x_active_model__mutmut_14'] = x_active_model__mutmut_14 # type: ignore # mutmut generated
mutants_x_active_model__mutmut['x_active_model__mutmut_15'] = x_active_model__mutmut_15 # type: ignore # mutmut generated
mutants_x_active_model__mutmut['x_active_model__mutmut_16'] = x_active_model__mutmut_16 # type: ignore # mutmut generated
mutants_x_active_model__mutmut['x_active_model__mutmut_17'] = x_active_model__mutmut_17 # type: ignore # mutmut generated
mutants_x_active_model__mutmut['x_active_model__mutmut_18'] = x_active_model__mutmut_18 # type: ignore # mutmut generated
mutants_x_active_model__mutmut['x_active_model__mutmut_19'] = x_active_model__mutmut_19 # type: ignore # mutmut generated
mutants_x_active_model__mutmut['x_active_model__mutmut_20'] = x_active_model__mutmut_20 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_get_llm__mutmut)
def get_llm(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_orig(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_1(*, temperature: float = 1.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_2(*, temperature: float = 0.1, max_tokens: int = 513, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_3(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "XXPulseCareXX"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_4(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "pulsecare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_5(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PULSECARE"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_6(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = None

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_7(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider != "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_8(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "XXgoogleXX":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_9(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "GOOGLE":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_10(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=None,
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_11(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=None,
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_12(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=None,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_13(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=None,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_14(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_15(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_16(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_17(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_18(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv(None, _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_19(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", None),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_20(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv(_DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_21(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", ),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_22(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("XXGOOGLE_MODELXX", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_23(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("google_model", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_24(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv(None),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_25(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("XXGOOGLE_API_KEYXX"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_26(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("google_api_key"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_27(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider != "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_28(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "XXopenrouterXX":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_29(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "OPENROUTER":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_30(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=None,
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_31(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=None,
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_32(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base=None,
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_33(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers=None,
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_34(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=None,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_35(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=None,
        )

    return None


def x_get_llm__mutmut_36(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_37(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_38(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_39(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_40(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_41(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            )

    return None


def x_get_llm__mutmut_42(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv(None, _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_43(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", None),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_44(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv(_DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_45(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", ),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_46(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("XXOPENROUTER_MODELXX", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_47(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("openrouter_model", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_48(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv(None),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_49(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("XXOPENROUTER_API_KEYXX"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_50(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("openrouter_api_key"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_51(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="XXhttps://openrouter.ai/api/v1XX",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_52(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="HTTPS://OPENROUTER.AI/API/V1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_53(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "XXHTTP-RefererXX": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_54(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "http-referer": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_55(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-REFERER": "https://pulsecare.local",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_56(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "XXhttps://pulsecare.localXX",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_57(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "HTTPS://PULSECARE.LOCAL",
                "X-Title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_58(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "XXX-TitleXX": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_59(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "x-title": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None


def x_get_llm__mutmut_60(*, temperature: float = 0.1, max_tokens: int = 512, title: str = "PulseCare"):
    """
    Build a configured LLM client for whichever provider is set. Returns None
    when no provider is configured so callers can fall back to deterministic
    logic without special-casing a missing key.

    Args:
        temperature: sampling temperature; clinical tasks use ~0.1
        max_tokens: caps output length — keeps per-call cost predictable and
                    avoids OpenRouter's "you must pre-fund the full context"
                    behaviour.
        title: shown in OpenRouter's dashboard for traffic attribution;
               ignored by Google.
    """
    provider = active_provider()

    if provider == "google":
        # Imported lazily so the dependency is only required when actually used.
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=os.getenv("GOOGLE_MODEL", _DEFAULT_GOOGLE_MODEL),
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=temperature,
            max_output_tokens=max_tokens,
        )

    if provider == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=os.getenv("OPENROUTER_MODEL", _DEFAULT_OPENROUTER_MODEL),
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://pulsecare.local",
                "X-TITLE": title,
            },
            temperature=temperature,
            max_tokens=max_tokens,
        )

    return None

mutants_x_get_llm__mutmut['_mutmut_orig'] = x_get_llm__mutmut_orig # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_1'] = x_get_llm__mutmut_1 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_2'] = x_get_llm__mutmut_2 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_3'] = x_get_llm__mutmut_3 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_4'] = x_get_llm__mutmut_4 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_5'] = x_get_llm__mutmut_5 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_6'] = x_get_llm__mutmut_6 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_7'] = x_get_llm__mutmut_7 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_8'] = x_get_llm__mutmut_8 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_9'] = x_get_llm__mutmut_9 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_10'] = x_get_llm__mutmut_10 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_11'] = x_get_llm__mutmut_11 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_12'] = x_get_llm__mutmut_12 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_13'] = x_get_llm__mutmut_13 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_14'] = x_get_llm__mutmut_14 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_15'] = x_get_llm__mutmut_15 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_16'] = x_get_llm__mutmut_16 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_17'] = x_get_llm__mutmut_17 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_18'] = x_get_llm__mutmut_18 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_19'] = x_get_llm__mutmut_19 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_20'] = x_get_llm__mutmut_20 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_21'] = x_get_llm__mutmut_21 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_22'] = x_get_llm__mutmut_22 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_23'] = x_get_llm__mutmut_23 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_24'] = x_get_llm__mutmut_24 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_25'] = x_get_llm__mutmut_25 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_26'] = x_get_llm__mutmut_26 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_27'] = x_get_llm__mutmut_27 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_28'] = x_get_llm__mutmut_28 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_29'] = x_get_llm__mutmut_29 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_30'] = x_get_llm__mutmut_30 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_31'] = x_get_llm__mutmut_31 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_32'] = x_get_llm__mutmut_32 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_33'] = x_get_llm__mutmut_33 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_34'] = x_get_llm__mutmut_34 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_35'] = x_get_llm__mutmut_35 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_36'] = x_get_llm__mutmut_36 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_37'] = x_get_llm__mutmut_37 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_38'] = x_get_llm__mutmut_38 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_39'] = x_get_llm__mutmut_39 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_40'] = x_get_llm__mutmut_40 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_41'] = x_get_llm__mutmut_41 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_42'] = x_get_llm__mutmut_42 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_43'] = x_get_llm__mutmut_43 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_44'] = x_get_llm__mutmut_44 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_45'] = x_get_llm__mutmut_45 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_46'] = x_get_llm__mutmut_46 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_47'] = x_get_llm__mutmut_47 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_48'] = x_get_llm__mutmut_48 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_49'] = x_get_llm__mutmut_49 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_50'] = x_get_llm__mutmut_50 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_51'] = x_get_llm__mutmut_51 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_52'] = x_get_llm__mutmut_52 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_53'] = x_get_llm__mutmut_53 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_54'] = x_get_llm__mutmut_54 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_55'] = x_get_llm__mutmut_55 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_56'] = x_get_llm__mutmut_56 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_57'] = x_get_llm__mutmut_57 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_58'] = x_get_llm__mutmut_58 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_59'] = x_get_llm__mutmut_59 # type: ignore # mutmut generated
mutants_x_get_llm__mutmut['x_get_llm__mutmut_60'] = x_get_llm__mutmut_60 # type: ignore # mutmut generated
