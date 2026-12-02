from datetime import date, datetime, timezone
from typing import Annotated, Literal
import re

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, field_validator, model_validator

Label = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=500)]
Rating = Annotated[float, Field(ge=1, le=5)]


class Record(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid", allow_inf_nan=False)


class Business(Record):
    business_id: Label
    name: Label
    category: Label | None = None
    overall_rating: Rating | None = None
    total_reviews: int | None = Field(default=None, ge=0)


class Review(Record):
    review_id: Label
    rating: Rating | None = None
    text: str | None = None
    published: str | None = None
    modified: str | None = None
    response: str | None = None

    @field_validator("published", "modified")
    @classmethod
    def normalize(cls, value):
        if value is None:
            return None
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
            return date.fromisoformat(value).isoformat()
        if not re.fullmatch(
            r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d{1,6})?(Z|[+-]\d{2}:[0-5]\d)", value
        ):
            raise ValueError("expected a date or timestamp with offset")
        return datetime.fromisoformat(value).astimezone(timezone.utc).isoformat(timespec="microseconds")

    @model_validator(mode="after")
    def check(self):
        if self.rating is None and not (self.text or "").strip():
            raise ValueError("rating or text required")
        if self.modified and self.published:
            size = min(len(self.modified), len(self.published))
            if self.modified[:size] < self.published[:size]:
                raise ValueError("modification before publication")
        return self


class Batch(Record):
    origin: Literal["synthetic", "first-party"]
    source: Label
    business: Business
    reviews: list[Review]
