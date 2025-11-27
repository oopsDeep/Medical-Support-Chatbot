from src.schemas.medical_history import MedicalHistory

def test_medical_history_json():
    mh = MedicalHistory(
        age=30,
        gender="male",
        symptoms=["fever"],
        duration="2 days",
        allergies=["dust"],
        medications=["paracetamol"],
        past_conditions=["asthma"]
    )

    data = mh.to_json()

    assert data["age"] == 30
    assert data["gender"] == "male"
    assert data["symptoms"] == ["fever"]
    assert data["duration"] == "2 days"
    assert data["allergies"] == ["dust"]
    assert data["medications"] == ["paracetamol"]
    assert data["past_conditions"] == ["asthma"]
