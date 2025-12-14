from pydantic import BaseModel, Field
from typing import Optional, List, Dict
from datetime import datetime


class User(BaseModel):
	name: str
	email: str
	passwordHash: str
	createdAt: datetime = Field(default_factory=datetime.utcnow)
	profile: Optional[Dict] = Field(default_factory=dict)


class SessionTranscriptEntry(BaseModel):
	ts: float
	text: str
	audioUrl: Optional[str] = None


class AIResponseEntry(BaseModel):
	text: str
	audioUrl: Optional[str] = None
	feedback: Optional[Dict] = Field(default_factory=dict)


class Session(BaseModel):
	userId: str
	lessonId: Optional[str] = None
	startedAt: datetime = Field(default_factory=datetime.utcnow)
	endedAt: Optional[datetime] = None
	transcript: List[SessionTranscriptEntry] = Field(default_factory=list)
	aiResponses: List[AIResponseEntry] = Field(default_factory=list)
	score: Optional[Dict] = Field(default_factory=dict)