import hashlib
import math
from typing import List
from backend.app.core.config import settings

# Global cache for sentence transformer model if loaded
_local_model = None
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x__get_mock_embedding__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__get_mock_embedding__mutmut)
def _get_mock_embedding(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_orig(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_1(text: str, dim: int = 385) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_2(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = None
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_3(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.upper().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_4(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = None
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_5(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] / dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_6(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [1.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_7(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_8(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = None
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_9(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(None, 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_10(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), None)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_11(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_12(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), )
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_13(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(None).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_14(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode(None)).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_15(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("XXutf-8XX")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_16(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("UTF-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_17(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 17)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_18(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = None
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_19(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h / dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_20(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = None
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_21(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) / dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_22(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h << 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_23(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 17) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_24(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = None
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_25(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) / dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_26(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h << 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_27(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 33) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_28(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] = 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_29(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] -= 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_30(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 2.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_31(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] = 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_32(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] -= 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_33(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 1.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_34(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] = 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_35(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] -= 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_36(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 1.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_37(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = None
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_38(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(None)
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_39(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(None))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_40(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x / x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_41(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm >= 0:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_42(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 1:
        vec = [x / norm for x in vec]
    return vec


def x__get_mock_embedding__mutmut_43(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = None
    return vec


def x__get_mock_embedding__mutmut_44(text: str, dim: int = 384) -> List[float]:
    """
    Generate a deterministic, normalized pseudo-embedding vector for text.
    Uses SHA-256 character hashes with token frequency weighting so that
    semantically identical or overlapping words produce higher cosine similarity.
    """
    words = text.lower().split()
    vec = [0.0] * dim
    if not words:
        return vec
        
    for word in words:
        h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
        # Distribute hash influence across multiple dimensions
        idx1 = h % dim
        idx2 = (h >> 16) % dim
        idx3 = (h >> 32) % dim
        vec[idx1] += 1.0
        vec[idx2] += 0.5
        vec[idx3] += 0.25

    # L2 Normalization
    norm = math.sqrt(sum(x * x for x in vec))
    if norm > 0:
        vec = [x * norm for x in vec]
    return vec

mutants_x__get_mock_embedding__mutmut['_mutmut_orig'] = x__get_mock_embedding__mutmut_orig # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_1'] = x__get_mock_embedding__mutmut_1 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_2'] = x__get_mock_embedding__mutmut_2 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_3'] = x__get_mock_embedding__mutmut_3 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_4'] = x__get_mock_embedding__mutmut_4 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_5'] = x__get_mock_embedding__mutmut_5 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_6'] = x__get_mock_embedding__mutmut_6 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_7'] = x__get_mock_embedding__mutmut_7 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_8'] = x__get_mock_embedding__mutmut_8 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_9'] = x__get_mock_embedding__mutmut_9 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_10'] = x__get_mock_embedding__mutmut_10 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_11'] = x__get_mock_embedding__mutmut_11 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_12'] = x__get_mock_embedding__mutmut_12 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_13'] = x__get_mock_embedding__mutmut_13 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_14'] = x__get_mock_embedding__mutmut_14 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_15'] = x__get_mock_embedding__mutmut_15 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_16'] = x__get_mock_embedding__mutmut_16 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_17'] = x__get_mock_embedding__mutmut_17 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_18'] = x__get_mock_embedding__mutmut_18 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_19'] = x__get_mock_embedding__mutmut_19 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_20'] = x__get_mock_embedding__mutmut_20 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_21'] = x__get_mock_embedding__mutmut_21 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_22'] = x__get_mock_embedding__mutmut_22 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_23'] = x__get_mock_embedding__mutmut_23 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_24'] = x__get_mock_embedding__mutmut_24 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_25'] = x__get_mock_embedding__mutmut_25 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_26'] = x__get_mock_embedding__mutmut_26 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_27'] = x__get_mock_embedding__mutmut_27 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_28'] = x__get_mock_embedding__mutmut_28 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_29'] = x__get_mock_embedding__mutmut_29 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_30'] = x__get_mock_embedding__mutmut_30 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_31'] = x__get_mock_embedding__mutmut_31 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_32'] = x__get_mock_embedding__mutmut_32 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_33'] = x__get_mock_embedding__mutmut_33 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_34'] = x__get_mock_embedding__mutmut_34 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_35'] = x__get_mock_embedding__mutmut_35 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_36'] = x__get_mock_embedding__mutmut_36 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_37'] = x__get_mock_embedding__mutmut_37 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_38'] = x__get_mock_embedding__mutmut_38 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_39'] = x__get_mock_embedding__mutmut_39 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_40'] = x__get_mock_embedding__mutmut_40 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_41'] = x__get_mock_embedding__mutmut_41 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_42'] = x__get_mock_embedding__mutmut_42 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_43'] = x__get_mock_embedding__mutmut_43 # type: ignore # mutmut generated
mutants_x__get_mock_embedding__mutmut['x__get_mock_embedding__mutmut_44'] = x__get_mock_embedding__mutmut_44 # type: ignore # mutmut generated
mutants_x_get_embedding__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_get_embedding__mutmut)
def get_embedding(text: str) -> List[float]:
    """Compute dense embedding vector for a single text string."""
    provider = settings.EMBEDDING_PROVIDER.lower()
    dim = settings.EMBEDDING_DIMENSION
    
    if provider == "mock":
        return _get_mock_embedding(text, dim)
        
    elif provider in ["huggingface", "sentence-transformers"]:
        global _local_model
        if _local_model is None:
            from sentence_transformers import SentenceTransformer
            _local_model = SentenceTransformer(settings.EMBEDDING_MODEL)
        emb = _local_model.encode(text, normalize_embeddings=True)
        return emb.tolist()
        
    elif provider == "gemini" and settings.LLM_API_KEY:
        try:
            from google import genai
            client = genai.Client(api_key=settings.LLM_API_KEY)
            resp = client.models.embed_content(
                model=settings.EMBEDDING_MODEL,
                contents=text,
            )
            return resp.embedding.values
        except Exception:
            return _get_mock_embedding(text, dim)
            
    else:
        return _get_mock_embedding(text, dim)


def x_get_embedding__mutmut_orig(text: str) -> List[float]:
    """Compute dense embedding vector for a single text string."""
    provider = settings.EMBEDDING_PROVIDER.lower()
    dim = settings.EMBEDDING_DIMENSION
    
    if provider == "mock":
        return _get_mock_embedding(text, dim)
        
    elif provider in ["huggingface", "sentence-transformers"]:
        global _local_model
        if _local_model is None:
            from sentence_transformers import SentenceTransformer
            _local_model = SentenceTransformer(settings.EMBEDDING_MODEL)
        emb = _local_model.encode(text, normalize_embeddings=True)
        return emb.tolist()
        
    elif provider == "gemini" and settings.LLM_API_KEY:
        try:
            from google import genai
            client = genai.Client(api_key=settings.LLM_API_KEY)
            resp = client.models.embed_content(
                model=settings.EMBEDDING_MODEL,
                contents=text,
            )
            return resp.embedding.values
        except Exception:
            return _get_mock_embedding(text, dim)
            
    else:
        return _get_mock_embedding(text, dim)


def x_get_embedding__mutmut_1(text: str) -> List[float]:
    """Compute dense embedding vector for a single text string."""
    provider = None
    dim = settings.EMBEDDING_DIMENSION
    
    if provider == "mock":
        return _get_mock_embedding(text, dim)
        
    elif provider in ["huggingface", "sentence-transformers"]:
        global _local_model
        if _local_model is None:
            from sentence_transformers import SentenceTransformer
            _local_model = SentenceTransformer(settings.EMBEDDING_MODEL)
        emb = _local_model.encode(text, normalize_embeddings=True)
        return emb.tolist()
        
    elif provider == "gemini" and settings.LLM_API_KEY:
        try:
            from google import genai
            client = genai.Client(api_key=settings.LLM_API_KEY)
            resp = client.models.embed_content(
                model=settings.EMBEDDING_MODEL,
                contents=text,
            )
            return resp.embedding.values
        except Exception:
            return _get_mock_embedding(text, dim)
            
    else:
        return _get_mock_embedding(text, dim)


def x_get_embedding__mutmut_2(text: str) -> List[float]:
    """Compute dense embedding vector for a single text string."""
    provider = settings.EMBEDDING_PROVIDER.upper()
    dim = settings.EMBEDDING_DIMENSION
    
    if provider == "mock":
        return _get_mock_embedding(text, dim)
        
    elif provider in ["huggingface", "sentence-transformers"]:
        global _local_model
        if _local_model is None:
            from sentence_transformers import SentenceTransformer
            _local_model = SentenceTransformer(settings.EMBEDDING_MODEL)
        emb = _local_model.encode(text, normalize_embeddings=True)
        return emb.tolist()
        
    elif provider == "gemini" and settings.LLM_API_KEY:
        try:
            from google import genai
            client = genai.Client(api_key=settings.LLM_API_KEY)
            resp = client.models.embed_content(
                model=settings.EMBEDDING_MODEL,
                contents=text,
            )
            return resp.embedding.values
        except Exception:
            return _get_mock_embedding(text, dim)
            
    else:
        return _get_mock_embedding(text, dim)


def x_get_embedding__mutmut_3(text: str) -> List[float]:
    """Compute dense embedding vector for a single text string."""
    provider = settings.EMBEDDING_PROVIDER.lower()
    dim = None
    
    if provider == "mock":
        return _get_mock_embedding(text, dim)
        
    elif provider in ["huggingface", "sentence-transformers"]:
        global _local_model
        if _local_model is None:
            from sentence_transformers import SentenceTransformer
            _local_model = SentenceTransformer(settings.EMBEDDING_MODEL)
        emb = _local_model.encode(text, normalize_embeddings=True)
        return emb.tolist()
        
    elif provider == "gemini" and settings.LLM_API_KEY:
        try:
            from google import genai
            client = genai.Client(api_key=settings.LLM_API_KEY)
            resp = client.models.embed_content(
                model=settings.EMBEDDING_MODEL,
                contents=text,
            )
            return resp.embedding.values
        except Exception:
            return _get_mock_embedding(text, dim)
            
    else:
        return _get_mock_embedding(text, dim)


def x_get_embedding__mutmut_4(text: str) -> List[float]:
    """Compute dense embedding vector for a single text string."""
    provider = settings.EMBEDDING_PROVIDER.lower()
    dim = settings.EMBEDDING_DIMENSION
    
    if provider != "mock":
        return _get_mock_embedding(text, dim)
        
    elif provider in ["huggingface", "sentence-transformers"]:
        global _local_model
        if _local_model is None:
            from sentence_transformers import SentenceTransformer
            _local_model = SentenceTransformer(settings.EMBEDDING_MODEL)
        emb = _local_model.encode(text, normalize_embeddings=True)
        return emb.tolist()
        
    elif provider == "gemini" and settings.LLM_API_KEY:
        try:
            from google import genai
            client = genai.Client(api_key=settings.LLM_API_KEY)
            resp = client.models.embed_content(
                model=settings.EMBEDDING_MODEL,
                contents=text,
            )
            return resp.embedding.values
        except Exception:
            return _get_mock_embedding(text, dim)
            
    else:
        return _get_mock_embedding(text, dim)


def x_get_embedding__mutmut_5(text: str) -> List[float]:
    """Compute dense embedding vector for a single text string."""
    provider = settings.EMBEDDING_PROVIDER.lower()
    dim = settings.EMBEDDING_DIMENSION
    
    if provider == "XXmockXX":
        return _get_mock_embedding(text, dim)
        
    elif provider in ["huggingface", "sentence-transformers"]:
        global _local_model
        if _local_model is None:
            from sentence_transformers import SentenceTransformer
            _local_model = SentenceTransformer(settings.EMBEDDING_MODEL)
        emb = _local_model.encode(text, normalize_embeddings=True)
        return emb.tolist()
        
    elif provider == "gemini" and settings.LLM_API_KEY:
        try:
            from google import genai
            client = genai.Client(api_key=settings.LLM_API_KEY)
            resp = client.models.embed_content(
                model=settings.EMBEDDING_MODEL,
                contents=text,
            )
            return resp.embedding.values
        except Exception:
            return _get_mock_embedding(text, dim)
            
    else:
        return _get_mock_embedding(text, dim)


def x_get_embedding__mutmut_6(text: str) -> List[float]:
    """Compute dense embedding vector for a single text string."""
    provider = settings.EMBEDDING_PROVIDER.lower()
    dim = settings.EMBEDDING_DIMENSION
    
    if provider == "MOCK":
        return _get_mock_embedding(text, dim)
        
    elif provider in ["huggingface", "sentence-transformers"]:
        global _local_model
        if _local_model is None:
            from sentence_transformers import SentenceTransformer
            _local_model = SentenceTransformer(settings.EMBEDDING_MODEL)
        emb = _local_model.encode(text, normalize_embeddings=True)
        return emb.tolist()
        
    elif provider == "gemini" and settings.LLM_API_KEY:
        try:
            from google import genai
            client = genai.Client(api_key=settings.LLM_API_KEY)
            resp = client.models.embed_content(
                model=settings.EMBEDDING_MODEL,
                contents=text,
            )
            return resp.embedding.values
        except Exception:
            return _get_mock_embedding(text, dim)
            
    else:
        return _get_mock_embedding(text, dim)


def x_get_embedding__mutmut_7(text: str) -> List[float]:
    """Compute dense embedding vector for a single text string."""
    provider = settings.EMBEDDING_PROVIDER.lower()
    dim = settings.EMBEDDING_DIMENSION
    
    if provider == "mock":
        return _get_mock_embedding(None, dim)
        
    elif provider in ["huggingface", "sentence-transformers"]:
        global _local_model
        if _local_model is None:
            from sentence_transformers import SentenceTransformer
            _local_model = SentenceTransformer(settings.EMBEDDING_MODEL)
        emb = _local_model.encode(text, normalize_embeddings=True)
        return emb.tolist()
        
    elif provider == "gemini" and settings.LLM_API_KEY:
        try:
            from google import genai
            client = genai.Client(api_key=settings.LLM_API_KEY)
            resp = client.models.embed_content(
                model=settings.EMBEDDING_MODEL,
                contents=text,
            )
            return resp.embedding.values
        except Exception:
            return _get_mock_embedding(text, dim)
            
    else:
        return _get_mock_embedding(text, dim)


def x_get_embedding__mutmut_8(text: str) -> List[float]:
    """Compute dense embedding vector for a single text string."""
    provider = settings.EMBEDDING_PROVIDER.lower()
    dim = settings.EMBEDDING_DIMENSION
    
    if provider == "mock":
        return _get_mock_embedding(text, None)
        
    elif provider in ["huggingface", "sentence-transformers"]:
        global _local_model
        if _local_model is None:
            from sentence_transformers import SentenceTransformer
            _local_model = SentenceTransformer(settings.EMBEDDING_MODEL)
        emb = _local_model.encode(text, normalize_embeddings=True)
        return emb.tolist()
        
    elif provider == "gemini" and settings.LLM_API_KEY:
        try:
            from google import genai
            client = genai.Client(api_key=settings.LLM_API_KEY)
            resp = client.models.embed_content(
                model=settings.EMBEDDING_MODEL,
                contents=text,
            )
            return resp.embedding.values
        except Exception:
            return _get_mock_embedding(text, dim)
            
    else:
        return _get_mock_embedding(text, dim)


def x_get_embedding__mutmut_9(text: str) -> List[float]:
    """Compute dense embedding vector for a single text string."""
    provider = settings.EMBEDDING_PROVIDER.lower()
    dim = settings.EMBEDDING_DIMENSION
    
    if provider == "mock":
        return _get_mock_embedding(dim)
        
    elif provider in ["huggingface", "sentence-transformers"]:
        global _local_model
        if _local_model is None:
            from sentence_transformers import SentenceTransformer
            _local_model = SentenceTransformer(settings.EMBEDDING_MODEL)
        emb = _local_model.encode(text, normalize_embeddings=True)
        return emb.tolist()
        
    elif provider == "gemini" and settings.LLM_API_KEY:
        try:
            from google import genai
            client = genai.Client(api_key=settings.LLM_API_KEY)
            resp = client.models.embed_content(
                model=settings.EMBEDDING_MODEL,
                contents=text,
            )
            return resp.embedding.values
        except Exception:
            return _get_mock_embedding(text, dim)
            
    else:
        return _get_mock_embedding(text, dim)


def x_get_embedding__mutmut_10(text: str) -> List[float]:
    """Compute dense embedding vector for a single text string."""
    provider = settings.EMBEDDING_PROVIDER.lower()
    dim = settings.EMBEDDING_DIMENSION
    
    if provider == "mock":
        return _get_mock_embedding(text, )
        
    elif provider in ["huggingface", "sentence-transformers"]:
        global _local_model
        if _local_model is None:
            from sentence_transformers import SentenceTransformer
            _local_model = SentenceTransformer(settings.EMBEDDING_MODEL)
        emb = _local_model.encode(text, normalize_embeddings=True)
        return emb.tolist()
        
    elif provider == "gemini" and settings.LLM_API_KEY:
        try:
            from google import genai
            client = genai.Client(api_key=settings.LLM_API_KEY)
            resp = client.models.embed_content(
                model=settings.EMBEDDING_MODEL,
                contents=text,
            )
            return resp.embedding.values
        except Exception:
            return _get_mock_embedding(text, dim)
            
    else:
        return _get_mock_embedding(text, dim)

mutants_x_get_embedding__mutmut['_mutmut_orig'] = x_get_embedding__mutmut_orig # type: ignore # mutmut generated
mutants_x_get_embedding__mutmut['x_get_embedding__mutmut_1'] = x_get_embedding__mutmut_1 # type: ignore # mutmut generated
mutants_x_get_embedding__mutmut['x_get_embedding__mutmut_2'] = x_get_embedding__mutmut_2 # type: ignore # mutmut generated
mutants_x_get_embedding__mutmut['x_get_embedding__mutmut_3'] = x_get_embedding__mutmut_3 # type: ignore # mutmut generated
mutants_x_get_embedding__mutmut['x_get_embedding__mutmut_4'] = x_get_embedding__mutmut_4 # type: ignore # mutmut generated
mutants_x_get_embedding__mutmut['x_get_embedding__mutmut_5'] = x_get_embedding__mutmut_5 # type: ignore # mutmut generated
mutants_x_get_embedding__mutmut['x_get_embedding__mutmut_6'] = x_get_embedding__mutmut_6 # type: ignore # mutmut generated
mutants_x_get_embedding__mutmut['x_get_embedding__mutmut_7'] = x_get_embedding__mutmut_7 # type: ignore # mutmut generated
mutants_x_get_embedding__mutmut['x_get_embedding__mutmut_8'] = x_get_embedding__mutmut_8 # type: ignore # mutmut generated
mutants_x_get_embedding__mutmut['x_get_embedding__mutmut_9'] = x_get_embedding__mutmut_9 # type: ignore # mutmut generated
mutants_x_get_embedding__mutmut['x_get_embedding__mutmut_10'] = x_get_embedding__mutmut_10 # type: ignore # mutmut generated


def get_embeddings_batch(texts: List[str]) -> List[List[float]]:
    """Compute embeddings for a batch of strings."""
    return [get_embedding(t) for t in texts]
mutants_x_cosine_similarity__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_cosine_similarity__mutmut)
def cosine_similarity(v1: List[float], v2: List[float]) -> float:
    """Calculate cosine similarity between two normalized vectors."""
    if len(v1) != len(v2) or not v1:
        return 0.0
    dot = sum(a * b for a, b in zip(v1, v2))
    return float(dot)


def x_cosine_similarity__mutmut_orig(v1: List[float], v2: List[float]) -> float:
    """Calculate cosine similarity between two normalized vectors."""
    if len(v1) != len(v2) or not v1:
        return 0.0
    dot = sum(a * b for a, b in zip(v1, v2))
    return float(dot)


def x_cosine_similarity__mutmut_1(v1: List[float], v2: List[float]) -> float:
    """Calculate cosine similarity between two normalized vectors."""
    if len(v1) != len(v2) and not v1:
        return 0.0
    dot = sum(a * b for a, b in zip(v1, v2))
    return float(dot)


def x_cosine_similarity__mutmut_2(v1: List[float], v2: List[float]) -> float:
    """Calculate cosine similarity between two normalized vectors."""
    if len(v1) == len(v2) or not v1:
        return 0.0
    dot = sum(a * b for a, b in zip(v1, v2))
    return float(dot)


def x_cosine_similarity__mutmut_3(v1: List[float], v2: List[float]) -> float:
    """Calculate cosine similarity between two normalized vectors."""
    if len(v1) != len(v2) or v1:
        return 0.0
    dot = sum(a * b for a, b in zip(v1, v2))
    return float(dot)


def x_cosine_similarity__mutmut_4(v1: List[float], v2: List[float]) -> float:
    """Calculate cosine similarity between two normalized vectors."""
    if len(v1) != len(v2) or not v1:
        return 1.0
    dot = sum(a * b for a, b in zip(v1, v2))
    return float(dot)


def x_cosine_similarity__mutmut_5(v1: List[float], v2: List[float]) -> float:
    """Calculate cosine similarity between two normalized vectors."""
    if len(v1) != len(v2) or not v1:
        return 0.0
    dot = None
    return float(dot)


def x_cosine_similarity__mutmut_6(v1: List[float], v2: List[float]) -> float:
    """Calculate cosine similarity between two normalized vectors."""
    if len(v1) != len(v2) or not v1:
        return 0.0
    dot = sum(None)
    return float(dot)


def x_cosine_similarity__mutmut_7(v1: List[float], v2: List[float]) -> float:
    """Calculate cosine similarity between two normalized vectors."""
    if len(v1) != len(v2) or not v1:
        return 0.0
    dot = sum(a / b for a, b in zip(v1, v2))
    return float(dot)


def x_cosine_similarity__mutmut_8(v1: List[float], v2: List[float]) -> float:
    """Calculate cosine similarity between two normalized vectors."""
    if len(v1) != len(v2) or not v1:
        return 0.0
    dot = sum(a * b for a, b in zip(None, v2))
    return float(dot)


def x_cosine_similarity__mutmut_9(v1: List[float], v2: List[float]) -> float:
    """Calculate cosine similarity between two normalized vectors."""
    if len(v1) != len(v2) or not v1:
        return 0.0
    dot = sum(a * b for a, b in zip(v1, None))
    return float(dot)


def x_cosine_similarity__mutmut_10(v1: List[float], v2: List[float]) -> float:
    """Calculate cosine similarity between two normalized vectors."""
    if len(v1) != len(v2) or not v1:
        return 0.0
    dot = sum(a * b for a, b in zip(v2))
    return float(dot)


def x_cosine_similarity__mutmut_11(v1: List[float], v2: List[float]) -> float:
    """Calculate cosine similarity between two normalized vectors."""
    if len(v1) != len(v2) or not v1:
        return 0.0
    dot = sum(a * b for a, b in zip(v1, ))
    return float(dot)


def x_cosine_similarity__mutmut_12(v1: List[float], v2: List[float]) -> float:
    """Calculate cosine similarity between two normalized vectors."""
    if len(v1) != len(v2) or not v1:
        return 0.0
    dot = sum(a * b for a, b in zip(v1, v2))
    return float(None)

mutants_x_cosine_similarity__mutmut['_mutmut_orig'] = x_cosine_similarity__mutmut_orig # type: ignore # mutmut generated
mutants_x_cosine_similarity__mutmut['x_cosine_similarity__mutmut_1'] = x_cosine_similarity__mutmut_1 # type: ignore # mutmut generated
mutants_x_cosine_similarity__mutmut['x_cosine_similarity__mutmut_2'] = x_cosine_similarity__mutmut_2 # type: ignore # mutmut generated
mutants_x_cosine_similarity__mutmut['x_cosine_similarity__mutmut_3'] = x_cosine_similarity__mutmut_3 # type: ignore # mutmut generated
mutants_x_cosine_similarity__mutmut['x_cosine_similarity__mutmut_4'] = x_cosine_similarity__mutmut_4 # type: ignore # mutmut generated
mutants_x_cosine_similarity__mutmut['x_cosine_similarity__mutmut_5'] = x_cosine_similarity__mutmut_5 # type: ignore # mutmut generated
mutants_x_cosine_similarity__mutmut['x_cosine_similarity__mutmut_6'] = x_cosine_similarity__mutmut_6 # type: ignore # mutmut generated
mutants_x_cosine_similarity__mutmut['x_cosine_similarity__mutmut_7'] = x_cosine_similarity__mutmut_7 # type: ignore # mutmut generated
mutants_x_cosine_similarity__mutmut['x_cosine_similarity__mutmut_8'] = x_cosine_similarity__mutmut_8 # type: ignore # mutmut generated
mutants_x_cosine_similarity__mutmut['x_cosine_similarity__mutmut_9'] = x_cosine_similarity__mutmut_9 # type: ignore # mutmut generated
mutants_x_cosine_similarity__mutmut['x_cosine_similarity__mutmut_10'] = x_cosine_similarity__mutmut_10 # type: ignore # mutmut generated
mutants_x_cosine_similarity__mutmut['x_cosine_similarity__mutmut_11'] = x_cosine_similarity__mutmut_11 # type: ignore # mutmut generated
mutants_x_cosine_similarity__mutmut['x_cosine_similarity__mutmut_12'] = x_cosine_similarity__mutmut_12 # type: ignore # mutmut generated
