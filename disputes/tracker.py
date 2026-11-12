import hashlib
from dataclasses import dataclass, field


@dataclass
class DisputeCase:
    case_id: str
    status: str = "open"
    evidence_hashes: list[str] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)

    def add_evidence(self, raw_text: str) -> str:
        digest = hashlib.sha256(raw_text.encode("utf-8")).hexdigest()
        self.evidence_hashes.append(digest)
        return digest

    def add_note(self, text: str) -> None:
        cleaned = text.strip()
        if not cleaned:
            raise ValueError("note cannot be empty")
        self.notes.append(cleaned)

    def close(self, resolution: str) -> None:
        if self.status != "open":
            raise RuntimeError("dispute already closed")
        self.add_note(f"RESOLUTION: {resolution}")
        self.status = "closed"
