from dataclasses import dataclass, field
from typing import List, Optional, Dict
import datetime

@dataclass
class Chunk:
    id: int
    content: str
    embedding: Optional[List[float]] = None  # سيتم تخزين الـ vector هنا
    source: Optional[str] = None
    metadata: Dict = field(default_factory=dict)
    created_at: datetime.datetime = field(default_factory=datetime.datetime.utcnow)

