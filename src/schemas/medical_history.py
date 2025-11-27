from dataclasses import dataclass, field


@dataclass
class MedicalHistory:
    # Core fields
    age: int | None = None
    gender: str | None = None
    symptoms: list[str] = field(default_factory=list)
    duration: str | None = None
    allergies: list[str] = field(default_factory=list)
    medications: list[str] = field(default_factory=list)
    past_conditions: list[str] = field(default_factory=list)

    # Internal intake progress
    step: int = 0  # 0..N-1 for intake questions order

    def to_json(self) -> dict:
        return {
            "age": self.age,
            "gender": self.gender,
            "symptoms": self.symptoms,
            "duration": self.duration,
            "allergies": self.allergies,
            "medications": self.medications,
            "past_conditions": self.past_conditions,
        }
