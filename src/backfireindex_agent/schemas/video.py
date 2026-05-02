from pydantic import BaseModel, Field
from typing import List, Optional, Dict


class Comment(BaseModel):
    comment_id: str
    text: str
    like_count: int = 0
    reply_count: int = 0
    created_at: Optional[str] = None


class InteractionStats(BaseModel):
    play_count: int = 0
    like_count: int = 0
    collect_count: int = 0
    share_count: int = 0
    comment_count: int = 0


class DebunkingVideoSample(BaseModel):
    video_id: str
    video_title: str
    video_url: Optional[str] = None
    cover_url: Optional[str] = None
    asr_text: str = ""
    ocr_text: str = ""
    caption_text: str = ""
    description: str = ""
    comments: List[Comment] = Field(default_factory=list)
    interaction_stats: InteractionStats = Field(default_factory=InteractionStats)
    metadata: Dict[str, str] = Field(default_factory=dict)
